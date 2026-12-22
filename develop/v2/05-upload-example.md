# 05 · V2 文件上传贯穿示例

## 1. 本例要演示的分工

沿用 V1 的教学假设：UTF-8 TXT，大小上限 1024 字节，成功返回 201，原始字节完整持久化，元数据关联正确。所有流程和代码片段均为说明，不是实际产品或已执行的测试报告。

本例演示开发建立唯一正式用例、日常复用、测试发现漏断言，以及新场景如何回流。完整的原有 8 条 ATDD、10 条 BDD、12 条 TDD 语义记录可在 [V1 示例](../v1.html#example) 阅读；本例不宣称仓库提供了可直接运行的产品适配器。

## 2. 固定语义契约

| 字段 | TDD-UP-002@2 的教学契约 |
| --- | --- |
| 来源 | REQ-UP@1、SYS-UP@1、DES-UP@1，合法上限 TXT 的完整持久化 |
| 主体与初态 | 租户 A 的 A1；独立空命名空间；存储和解析可用 |
| 固定输入 | txt-1024.txt，内容为 ASCII A 重复 1024 次；配置上限 1024 字节 |
| 动作 | A1 经 POST /api/files 上传一次；捕获响应 file_id；只读观察对应对象与元数据 |
| C1 | HTTP 201，file_id 为非空字符串 |
| C2 | 对象原始字节与本次固定输入逐字节一致 |
| C3 | 元数据 tenant_id=A、filename=txt-1024.txt、size=1024、status=READY，摘要与样本一致，object_key 指向该 file_id 的原对象 |
| 清理 | 删除本次对象、元数据及会话，核查无残留；失败明确报告 |

本例为便于阅读将固定样本明确为 1024 个 ASCII A，示意语义版本从 @1 更新为 @2；旧版本的样本和执行证据不能直接沿用。它仍是待实际项目确认的教学契约，不代表已批准变更。期望不能由读取到的元数据本身生成。

## 3. 开发 LOOP 生成并保存代码

登记唯一实例 `upload_contract.test_txt_1024_persist`。夹具、适配器、依赖和语义版本固定后，下次直接选择该实例执行，不让 AI 临场重写测试。下列片段只说明测试主体；`upload_env` 由真实项目实现隔离、观察及清理。

```python
import hashlib

def test_txt_1024_persist(upload_env):
    # semantic_id: TDD-UP-002@2
    payload = b"A" * 1024
    response = upload_env.upload_once("txt-1024.txt", payload)
    assert response.status == 201  # C1
    file_id = response.body["file_id"]
    assert isinstance(file_id, str) and file_id  # C1

    original = upload_env.read_original(file_id)
    assert original == payload  # C2，预期来自固定输入

    metadata = upload_env.read_metadata(file_id)
    expected = {
        "tenant_id": "A",
        "filename": "txt-1024.txt",
        "size": 1024,
        "status": "READY",
        "sha256": hashlib.sha256(payload).hexdigest(),
        "object_key": f"files/A/{file_id}/original",
    }
    # 遍历同一场景的条件字段，仍只有一个输入场景和一个独立结果。
    for field, value in expected.items():
        assert metadata[field] == value, f"C3: {field}"
```

`upload_env` 不得返回预制成功数据，也不能在只读观察时补写对象。Fixture 的清理失败必须暴露。开发先验证对象缺失或错误元数据会导致失败，再实现产品并执行同一实例，保存每轮实际记录。

## 4. 测试如何发现漏断言

假设开发的首版只检查 201 和对象字节，漏掉 C3。测试从语义基线逐条件对照，不能因为首版自测 PASS 就批准。

| 条件 | 审查发现 | 处理 |
| --- | --- | --- |
| C1 | 有状态码和非空 ID 断言 | 继续检查实际调用与响应 |
| C2 | 有原字节比较 | 用返回错误字节的受控对照核验检错 |
| C3 | 首版没有检查元数据完整契约 | 标记 CHANGES_REQUESTED，开发补齐全部字段 |

开发提交包含 C3 的新代码版本后，测试分别对错误租户、错误大小和错误对象关联做关键对照，确认失败指向正确条件。最后在目标构建真实运行。审查 APPROVED 与产品运行 PASS 各自引用证据；此处没有真实执行，因此不预填这些结论。

## 5. 测试如何挖掘遗漏场景

测试从“UTF-8 文本”和“按字节计大小”的要求发现：现有 ASCII 上限场景不能识别把字符数误当字节数的实现。提出候选 GAP-UP-001：内容固定为 341 个“中”加一个“A”，UTF-8 编码共 1024 字节，字符数 342。

| 阶段 | 动作与产物 |
| --- | --- |
| OPEN | 测试登记需求来源、确定样本、与已有 ASCII 场景的差异 |
| NEEDS_DECISION | 确认多字节输入是否在当前约定域内及其预期；未确认前不自动纳入 |
| ACCEPTED | 若负责人确认，新增独立语义 TDD-UP-013；需要验证前端内容展示时再明确对应验收范围 |
| 开发补充 | 固定夹具和版本，生成唯一实例 `test_utf8_1024_persist`，逐条件映射，修复产品并回归 |
| 测试复核 | 核对真实字节数、全部预期、检错证据和真实执行 |
| CLOSED | 当前基线下所需代码、独立审查及真实执行完成，附证据关闭 |

这是候选流程示范，未代表团队已经接受 TDD-UP-013。1025 字节的多字节拒绝场景是另一条候选，须另建确定输入与语义 ID，不能在同一个测试中随机选择。

## 6. 两个 LOOP 最终交付什么

开发交付产品变更、正式实例、映射、夹具与适配器、可重复执行命令和运行证据；测试交付独立场景台账、逐条件审查、负向对照、真实系统结果和关闭记录。

正式回归反复执行相同实例；新场景经过语义确认后加入集合。这样既复用开发投入，也保留测试发现“现有用例没有问到什么”的职责。
