# 基于 LangChain 的个人知识库问答助手项目计划

## 1. 项目目标

本项目从 0 到 1 实现一个基于 LangChain 的个人知识库问答助手，用于系统学习 LangChain 框架、RAG 检索增强生成、向量数据库、Prompt 编排、工作流设计和简单应用开发。

最终实现效果：

- 支持导入个人文档。
- 支持文档切分和向量化。
- 支持本地向量库持久化。
- 支持用户基于知识库提问。
- 支持返回答案和引用来源。
- 支持命令行问答。
- 支持 Streamlit 网页问答。
- 支持使用 LangGraph 表达工作流。

核心流程：

```text
文档 -> 加载 -> 切分 -> 向量化 -> 存入向量库
用户问题 -> 检索相关片段 -> 拼接上下文 -> 调用大模型 -> 返回答案和来源
```

---

## 2. 推荐技术栈

| 模块 | 技术 |
| --- | --- |
| 编程语言 | Python 3.10+ |
| LLM 编排 | LangChain |
| 工作流编排 | LangGraph |
| 向量数据库 | Qdrant Local，后续可扩展 Chroma / FAISS |
| 文档加载 | LangChain Document Loaders |
| Web 页面 | Streamlit |
| 配置管理 | python-dotenv |
| 测试 | pytest |
| 大模型 | Ollama 本地模型，后续可扩展 OpenAI / DeepSeek / 通义千问 |

当前项目实际选择：

| 类型 | 当前方案 |
| --- | --- |
| 聊天模型 | Ollama `qwen3.5:9b` |
| Embedding 模型 | Ollama `nomic-embed-text:latest` |
| 向量数据库 | Qdrant Local |
| 依赖管理 | 按需安装，项目稳定后再整理 `requirements.txt` |

推荐学习组合：

```text
LangChain + Ollama + Qdrant Local + Streamlit + LangGraph
```

如果希望完全本地运行，可以选择：

```text
LangChain + Ollama + Qdrant Local + Streamlit + LangGraph
```

---

## 3. 最终项目结构

说明：下面是完整目标结构。当前 MVP 已完成命令行版本和 Streamlit 网页问答界面，暂未实现 `src/graph.py`、`tests/` 和 `docs/`。当前实际使用 Qdrant Local 作为向量数据库，`qdrant_store/` 是已落地的向量库目录。

```text
personal-kb-assistant/
├── app.py
├── cli.py
├── ingest.py
├── config.py
├── requirements.txt
├── .env
├── .env.example
├── README.md
├── PROJECT_PLAN.md
├── data/
├── qdrant_store/
├── docs/
│   └── langchain-learning-notes.md
├── src/
│   ├── __init__.py
│   ├── loaders.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── llms.py
│   ├── retriever.py
│   ├── chains.py
│   ├── graph.py
│   └── prompts.py
└── tests/
    ├── test_splitter.py
    ├── test_sources.py
    └── test_retriever.py
```

### 项目结构详细说明

#### 根目录文件

| 文件 | 作用 | 主要功能 |
| --- | --- | --- |
| `app.py` | Web 应用入口 | 使用 Streamlit 启动网页问答界面，负责展示输入框、答案、引用来源、知识库状态和文件上传入口。 |
| `cli.py` | 命令行问答入口 | 提供终端交互式问答能力，适合在开发早期快速测试 Retriever、Chain 和 LangGraph 工作流是否正常。 |
| `ingest.py` | 知识库构建入口 | 负责执行完整入库流程：加载文档、切分文本、生成 Embedding、写入 Qdrant 本地向量库。每次新增或修改文档后，可以运行它重新构建知识库。 |
| `config.py` | 项目配置中心 | 统一读取 `.env` 中的配置，例如模型名称、API Key、数据目录、向量库目录、切分参数、检索数量等，避免配置散落在多个代码文件里。 |
| `requirements.txt` | Python 依赖清单 | 可选文件。当前学习阶段采用“用到哪个库，再安装哪个库”的方式；项目稳定后可以再把依赖整理进该文件。 |
| `.env` | 本地环境变量 | 保存本机真实配置，例如 Ollama 模型名、Qdrant 路径、切分参数等。该文件不建议提交到代码仓库。 |
| `.env.example` | 环境变量示例 | 提供配置模板，说明需要哪些环境变量。它不应该存放真实 API Key，而是给 `.env` 文件提供参考。 |
| `README.md` | 项目使用说明 | 面向使用者和未来的自己，说明项目是什么、如何安装、如何配置、如何导入文档、如何启动命令行和网页应用。 |
| `PROJECT_PLAN.md` | 项目实施计划 | 保存从 0 到 1 实现本项目的完整学习和开发计划，作为项目路线图。 |

#### 数据和产物目录

| 目录 | 作用 | 主要功能 |
| --- | --- | --- |
| `data/` | 原始知识库文档目录 | 存放需要被问答助手读取的个人文档，例如 `.txt`、`.md`、`.pdf`、`.docx` 文件。第一版可以手动把文件复制到这里，后续可通过网页上传。 |
| `qdrant_store/` | 向量数据库持久化目录 | 存放 Qdrant Local 生成的本地向量索引和元数据。运行 `ingest.py` 后会生成或更新这个目录。通常不需要手动编辑里面的文件。 |
| `docs/` | 项目文档和学习笔记目录 | 存放项目开发过程中的学习笔记、设计说明、问题记录和扩展文档。 |

#### docs 目录文件

| 文件 | 作用 | 主要功能 |
| --- | --- | --- |
| `docs/langchain-learning-notes.md` | LangChain 学习笔记 | 记录学习过程中的核心概念，例如 RAG、Document、Retriever、VectorStore、Chain、LangGraph、Prompt 设计和常见问题。 |

#### src 核心代码目录

`src/` 是项目最重要的代码目录，负责放置可复用的业务逻辑。根目录中的 `app.py`、`cli.py`、`ingest.py` 主要是入口文件，它们会调用 `src/` 里的模块完成具体工作。

| 文件 | 作用 | 主要功能 |
| --- | --- | --- |
| `src/__init__.py` | Python 包标识文件 | 让 `src` 目录可以被 Python 当作包来导入。通常可以为空，但它能让 `from src.loaders import ...` 这类导入方式更稳定。 |
| `src/loaders.py` | 文档加载模块 | 扫描 `data/` 目录，根据文件类型选择合适的 Loader，把原始文件转换成 LangChain 的 `Document` 对象，并保留文件名、路径、页码等 metadata。 |
| `src/splitter.py` | 文本切分模块 | 使用 `RecursiveCharacterTextSplitter` 等切分器，把长文档切成较小的 chunk，便于后续向量化和检索。 |
| `src/embeddings.py` | Embedding 模型模块 | 统一初始化文本向量模型，例如 OpenAI Embeddings、DeepSeek 兼容接口、通义千问 Embedding 或 Ollama 本地 Embedding。 |
| `src/llms.py` | 聊天模型模块 | 统一初始化聊天模型。当前使用 Ollama `ChatOllama`，后续可扩展 OpenAI 或其他兼容接口。 |
| `src/retriever.py` | 检索器模块 | 从 Qdrant 向量库中创建 Retriever，根据用户问题检索最相关的文档片段，并返回带 metadata 的结果。 |
| `src/prompts.py` | Prompt 模板模块 | 集中管理提示词模板，例如基础问答 Prompt、带引用来源的 Prompt、拒答 Prompt、相关性判断 Prompt 等。 |
| `src/chains.py` | LangChain Chain 模块 | 把 Retriever、Prompt、LLM、OutputParser 串成完整问答链，实现“用户问题 -> 检索上下文 -> 生成答案 -> 返回来源”的流程。 |
| `src/graph.py` | LangGraph 工作流模块 | 使用 LangGraph 把问答过程拆成多个节点，例如检索、判断上下文、生成答案、格式化来源，用显式状态图表达工作流。 |

#### tests 测试目录

`tests/` 用来保存自动化测试代码，帮助你确认核心功能没有被后续修改破坏。学习项目不需要一开始写大量测试，但建议保留基础测试。

| 文件 | 作用 | 主要功能 |
| --- | --- | --- |
| `tests/test_splitter.py` | 文本切分测试 | 测试文档是否能被正常切分、chunk 是否非空、metadata 是否能在切分后保留。 |
| `tests/test_sources.py` | 来源引用测试 | 测试答案来源是否能正确提取、去重和格式化，避免同一个文件重复显示多次。 |
| `tests/test_retriever.py` | 检索器测试 | 测试 Retriever 是否能从向量库返回符合预期的数据结构，例如返回文档列表、每个文档包含正文和 metadata。 |

### 文件之间的调用关系

#### 构建知识库流程

```text
ingest.py
  ↓
config.py
  ↓
src/loaders.py
  ↓
src/splitter.py
  ↓
src/embeddings.py
  ↓
qdrant_store/
```

说明：

1. `ingest.py` 是入口。
2. `config.py` 提供目录、模型和切分参数。
3. `src/loaders.py` 读取 `data/` 中的文档。
4. `src/splitter.py` 把文档切成 chunks。
5. `src/embeddings.py` 创建 Embedding 模型。
6. 最终写入 `qdrant_store/`。

#### 命令行问答流程

```text
cli.py
  ↓
config.py
  ↓
src/retriever.py
  ↓
src/prompts.py
  ↓
src/chains.py 或 src/graph.py
  ↓
返回答案和来源
```

说明：

1. `cli.py` 接收用户在终端输入的问题。
2. `src/retriever.py` 从向量库检索相关文档片段。
3. `src/prompts.py` 提供问答 Prompt。
4. `src/chains.py` 使用普通 LangChain Chain 生成答案。
5. `src/graph.py` 使用 LangGraph 工作流生成答案。
6. 最终在命令行显示答案和来源。

#### 网页问答流程

```text
app.py
  ↓
config.py
  ↓
src/chains.py 或 src/graph.py
  ↓
src/retriever.py
  ↓
qdrant_store/
  ↓
Streamlit 页面展示答案和来源
```

说明：

1. `app.py` 负责 Streamlit 页面展示。
2. 用户在网页输入问题。
3. 问题传给 Chain 或 Graph。
4. Chain 或 Graph 调用 Retriever 检索上下文。
5. LLM 根据上下文生成答案。
6. 页面展示答案和参考来源。

### 开发顺序建议

建议按下面顺序创建和实现文件：

```text
.env.example
.env
config.py
src/loaders.py
src/splitter.py
src/embeddings.py
ingest.py
src/retriever.py
src/llms.py
src/prompts.py
src/chains.py
cli.py
src/graph.py
app.py
tests/
README.md
docs/langchain-learning-notes.md
requirements.txt
```

这个顺序的好处是：先完成知识库构建，再完成检索，再完成问答，最后做界面和测试，学习曲线最平滑。`requirements.txt` 可以最后整理，因为当前项目采用按需安装依赖的学习方式。

当前已可用运行命令：

```bash
python ingest.py
python cli.py
python -m src.retriever "什么是 RAG？"
python -m src.chains
```

后续扩展后的运行命令：

```bash
streamlit run app.py
pytest
```

---

## 4. 阶段一：准备开发环境

### 目标

搭建 Python 项目骨架，准备依赖、配置文件和测试文档。

### 任务

1. 创建项目目录。
2. 创建 Python 虚拟环境。
3. 按功能逐步安装依赖。
4. 创建 `.env.example`。
5. 创建 `data/` 目录，用于存放知识库文档。
6. 创建 `src/` 目录，用于存放核心代码。
7. 创建 `tests/` 目录，用于存放测试代码。

### 推荐按需安装依赖

当前学习阶段不建议一开始安装所有依赖，推荐用到哪个库再安装哪个库。

| 阶段 | 命令 | 用途 |
| --- | --- | --- |
| LangChain Document | `pip install langchain-core` | 使用 LangChain `Document` 对象 |
| 文本切分 | `pip install langchain-text-splitters` | 使用 `RecursiveCharacterTextSplitter` |
| 配置读取 | `pip install python-dotenv` | 读取 `.env` 配置 |
| Ollama 集成 | `pip install langchain-ollama` | 使用 `ChatOllama` 和 `OllamaEmbeddings` |
| Qdrant 向量库 | `pip install qdrant-client langchain-qdrant` | 使用 Qdrant Local 保存和检索向量 |
| PDF 支持 | `pip install pypdf` | 读取普通文字型 PDF 文档 |
| Web 页面 | `pip install streamlit` | 后续实现网页问答界面 |
| 测试 | `pip install pytest` | 后续编写自动化测试 |

Ollama 桌面程序需要单独安装，并准备两个模型：聊天模型 `qwen3.5:9b` 和 Embedding 模型 `nomic-embed-text:latest`。

### 需要理解的知识点

| 概念 | 说明 |
| --- | --- |
| 虚拟环境 | 隔离项目依赖 |
| requirements.txt | 可选依赖清单，项目稳定后再整理 |
| .env | 保存 API Key 和运行配置 |
| data 目录 | 存放知识库原始文档 |

### 验收标准

```bash
python --version
pip list
```

项目目录清晰，依赖可以正常安装。

---

## 5. 阶段二：理解 RAG 核心流程

### 目标

理解个人知识库问答助手背后的基础架构。

### RAG 流程

```text
原始文档
  ↓
Document Loader 加载文档
  ↓
Text Splitter 切分文本
  ↓
Embeddings 生成向量
  ↓
VectorStore 存储向量
  ↓
Retriever 检索相关片段
  ↓
Prompt 拼接上下文和问题
  ↓
LLM 生成答案
  ↓
返回答案和来源
```

### 需要理解的 LangChain 概念

| 概念 | 用途 |
| --- | --- |
| Document Loader | 读取 PDF、Markdown、TXT、Word 等文档 |
| Document | LangChain 的基础文档对象 |
| Text Splitter | 把长文档切成小块 |
| Embeddings | 把文本转换成向量 |
| VectorStore | 存储和检索向量 |
| Retriever | 根据问题检索相关片段 |
| PromptTemplate | 控制大模型回答方式 |
| Chain | 把多个步骤串起来 |
| LangGraph | 用状态图表达复杂工作流 |

### 验收标准

能够用自己的话解释：

```text
为什么个人知识库问答需要“检索”而不是直接把所有文档交给大模型？
```

---

## 6. 阶段三：实现文档加载

当前状态：已支持 `.txt`、`.md` 和普通文字型 `.pdf` 文档。PDF 读取基于 `pypdf`，扫描版 PDF 后续需要 OCR 支持。

### 目标

读取 `data/` 目录下的文档，并转换成 LangChain `Document` 对象。

### 要实现的文件

```text
src/loaders.py
```

### 第一版支持格式

```text
.txt
.md
.pdf
```

### 后续可扩展格式

```text
.docx
.html
.csv
扫描版 PDF OCR
```

### 核心任务

1. 扫描 `data/` 目录。
2. 根据文件后缀选择对应 Loader。
3. 返回 `Document` 列表。
4. 给每个 Document 添加 metadata。
5. metadata 至少包含文件名、文件路径、页码等信息。

### 需要理解的知识点

| 概念 | 说明 |
| --- | --- |
| Document | LangChain 中的基础文档对象 |
| page_content | 文档正文 |
| metadata | 文档来源、页码等附加信息 |

### 验收标准

```bash
python -m src.loaders
```

能够输出：

```text
读取文档数量：N
示例内容：...
来源文件：...
```

---

## 7. 阶段四：实现文本切分

### 目标

把长文档切成适合检索的小块。

### 要实现的文件

```text
src/splitter.py
```

### 推荐切分器

```python
RecursiveCharacterTextSplitter
```

### 推荐参数

```python
chunk_size = 800
chunk_overlap = 120
```

### 为什么要切分文档

| 问题 | 原因 |
| --- | --- |
| 文档太长 | LLM 上下文长度有限 |
| 检索不准 | 大块文本包含过多无关内容 |
| 成本更高 | 每次传入模型的内容越多，成本越高 |
| 引用不清楚 | 小块文本更容易定位来源 |

### 建议实验

| chunk_size | 可能效果 |
| --- | --- |
| 300 | 更细，但上下文可能不足 |
| 800 | 较均衡，推荐初始值 |
| 1500 | 上下文更完整，但检索粒度更粗 |

### 验收标准

```bash
python -m src.splitter
```

能够输出：

```text
原始文档数量：N
切分后 chunk 数量：M
第一个 chunk 示例：...
```

---

## 8. 阶段五：实现 Embedding 和向量库入库

### 目标

把文档切片转换成向量，并写入本地 Qdrant 向量数据库。

### 要实现的文件

```text
src/embeddings.py
ingest.py
```

### ingest.py 职责

1. 加载文档。
2. 切分文档。
3. 初始化 embedding 模型。
4. 写入 Qdrant 向量库。
5. 持久化到 `qdrant_store/` 目录。

### 可选 Embedding 方案

| 方案 | 说明 |
| --- | --- |
| OpenAIEmbeddings | 稳定，教程多 |
| DashScope Embeddings | 国内使用方便 |
| OllamaEmbeddings | 当前项目采用方案，本地运行，不依赖云 API |

### 需要理解的知识点

| 概念 | 说明 |
| --- | --- |
| Embedding | 文本的语义向量表示 |
| Qdrant Local | 当前项目采用的本地向量数据库 |
| Chroma | 可选向量数据库。本项目在当前 Windows 环境中遇到写入卡住问题，暂不作为主线方案 |
| similarity search | 相似度检索 |
| path / persist directory | 向量库存储目录。当前 Qdrant 使用 `path=settings.qdrant_path` |

### 验收标准

```bash
python ingest.py
```

运行后生成：

```text
qdrant_store/
```

并输出：

```text
知识库构建完成
向量库目录: qdrant_store
Collection: personal_kb
```

---

## 9. 阶段六：实现 Retriever 检索器

### 目标

用户输入问题后，可以从向量库中找出相关片段。

### 要实现的文件

```text
src/retriever.py
```

### 推荐参数

```python
search_kwargs = {"k": 4}
```

### 测试方式

```bash
python -m src.retriever "我的知识库里讲了什么？"
```

### 期望输出

```text
命中文档 1: xxx.md
相关片段: ...

命中文档 2: yyy.pdf
相关片段: ...
```

### 需要理解的知识点

| 参数 | 说明 |
| --- | --- |
| k | 返回几个最相关片段 |
| score | 相似度分数 |
| metadata | 来源文件信息 |

### 验收标准

输入一个和文档相关的问题，可以返回合理片段。

---

## 10. 阶段七：实现基础问答 Chain

### 目标

把“检索 + LLM 回答”串起来。

### 要实现的文件

```text
src/prompts.py
src/llms.py
src/chains.py
cli.py
```

### 推荐 Prompt

```text
你是一个个人知识库问答助手。
请只根据提供的上下文回答问题。
如果上下文中没有答案，请说“我在知识库中没有找到相关信息”。
回答时尽量简洁、准确。
最后列出参考来源。
```

### 基础 Chain 流程

```text
question
  ↓
retriever
  ↓
documents
  ↓
prompt
  ↓
llm
  ↓
answer
```

### CLI 使用方式

```bash
python cli.py
```

示例问题：

```text
这个项目的核心目标是什么？
```

### 需要理解的知识点

| 概念 | 说明 |
| --- | --- |
| PromptTemplate | 提示词模板 |
| ChatOllama | LangChain 中调用 Ollama 聊天模型的封装 |
| PromptTemplate / ChatPromptTemplate | 提示词模板 |
| LCEL | LangChain Expression Language，后续可用于更函数式地组合链 |
| Runnable | LangChain 中可组合的执行单元 |
| StrOutputParser | 把模型输出转成字符串，后续优化时可使用 |

### 验收标准

可以在命令行连续问答，并返回答案。

---

## 11. 阶段八：加入引用来源

### 目标

让答案不仅回答问题，还告诉用户答案来自哪些文档。

### 要改进的文件

```text
src/chains.py
```

### 推荐返回结构

```python
{
    "answer": "...",
    "sources": [
        {"file": "xxx.md", "page": 1},
        {"file": "yyy.pdf", "page": 3}
    ]
}
```

### 核心任务

1. 保留 Retriever 返回文档的 metadata。
2. 从 metadata 中提取来源文件。
3. 对来源去重。
4. 在最终答案后显示来源。

### 输出示例

```text
答案：
你的知识库主要介绍了 LangChain RAG 项目的搭建流程。

参考来源：
1. langchain-notes.md
2. rag-guide.pdf，第 3 页
```

### 验收标准

每次回答都能显示引用来源。

---

## 12. 阶段九：加入 LangGraph 工作流

当前状态：已完成第一版 MVP。当前项目支持普通 LangChain Chain 和 LangGraph 显式工作流，并可以通过 `QA_WORKFLOW` 配置在两者之间切换。

### 目标

从普通 Chain 升级到显式工作流。

### 已实现文件

```text
src/graph.py
src/qa.py
```

`src/graph.py` 负责定义 LangGraph 工作流。

`src/qa.py` 负责提供统一问答入口，根据配置选择普通 Chain 或 LangGraph。

### 推荐工作流节点

```text
接收问题
  ↓
检索文档
  ↓
判断是否找到上下文
  ↓
生成答案
  ↓
格式化来源
  ↓
返回结果
```

第一版建议简化为：

```text
START
  ↓
retrieve
  ↓
should_generate
  ├── no_answer
  └── generate
  ↓
END
```

### 状态结构

```python
{
    "question": str,
    "documents": list,
    "context": str,
    "answer": str,
    "sources": list
}
```

### 工作流图

```text
START
  ↓
retrieve
  ↓
should_generate
  ├── no_answer → END
  └── generate_answer → END
END
```

### 条件分支

```text
如果没有检索到相关文档 -> 返回“知识库中没有相关信息”
如果检索到文档 -> 生成答案
```

### 需要理解的 LangGraph 概念

| 概念 | 说明 |
| --- | --- |
| State | 工作流中的共享数据 |
| Node | 工作流步骤 |
| Edge | 步骤之间的连接 |
| Conditional Edge | 条件分支 |
| START / END | 工作流开始和结束 |

### 已新增配置

```env
QA_WORKFLOW=chain
```

可选值：

```text
chain
graph
```

默认使用普通 Chain：

```text
QA_WORKFLOW=chain
```

切换 LangGraph：

```text
QA_WORKFLOW=graph
```

### 已新增依赖

```powershell
pip install langgraph
```

`langgraph` 已加入 `requirements.txt`。

### 已完成改动范围

1. 创建 `src/graph.py`，实现 `answer_question_with_graph(question: str)`。
2. 创建 `src/qa.py`，实现统一入口 `ask(question: str)`。
3. 在 `config.py` 中新增 `qa_workflow` 配置。
4. 在 `.env.example` 和 `.env` 中新增 `QA_WORKFLOW`。
5. 修改 `cli.py`，从 `src.qa` 导入 `ask`。
6. 修改 `app.py`，从 `src.qa` 导入 `ask`。
7. 在 Streamlit 侧边栏显示当前问答工作流。

### 验收标准

`cli.py` 和 `app.py` 可以通过 `QA_WORKFLOW` 配置选择普通 Chain 或 LangGraph 工作流。

---

## 13. 阶段十：实现 Streamlit 网页应用

当前状态：已完成第一版 MVP。

### 目标

让项目从脚本变成可交互应用。

### 要实现的文件

```text
app.py
```

### 页面功能

1. 标题：个人知识库问答助手。
2. 输入框：用户输入问题。
3. 按钮：提交问题。
4. 显示区域：展示答案。
5. 来源区域：展示引用文档。
6. 侧边栏：显示知识库状态。
7. 侧边栏提示新增或修改文档后需要运行 `python ingest.py`。

### 已完成能力

1. 页面标题和说明。
2. 问题输入框。
3. 提问按钮。
4. 检索知识库并调用本地模型生成答案。
5. 展示答案。
6. 展示参考来源。
7. 在侧边栏展示当前模型、Embedding、向量库、Qdrant 路径、Collection 和数据目录。

### 暂未支持能力

1. 文件上传。
2. 上传后自动重建知识库。
3. 聊天历史。
4. 流式输出。
5. 页面内切换模型或向量库。

### 第一版页面布局

```text
左侧：知识库信息
中间：提问框
下方：答案 + 来源
```

### 运行方式

```bash
streamlit run app.py
```

### 验收标准

浏览器中可以输入问题，并看到答案和来源。

---

## 14. 阶段十一：加入文档上传功能

### 目标

用户可以在网页中上传文档，不需要手动复制到 `data/`。

### 功能设计

1. Streamlit 侧边栏提供文件上传。
2. 上传文件保存到 `data/`。
3. 点击“重新构建知识库”。
4. 调用 ingest 流程。
5. 页面提示构建成功。

### 注意事项

不要每次用户提问都重新构建向量库。

推荐流程：

```text
上传文档 -> 手动点击重建 -> 更新 qdrant_store
```

### 验收标准

上传新文档并重建知识库后，助手可以回答新文档相关问题。

---

## 15. 阶段十二：加入配置管理

### 目标

让项目更容易维护和切换模型。

### 要实现的文件

```text
config.py
.env.example
```

### 推荐配置项

```env
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_CHAT_MODEL=qwen3.5:9b
OLLAMA_EMBEDDING_MODEL=nomic-embed-text:latest

VECTORSTORE_PROVIDER=qdrant
QDRANT_PATH=qdrant_store
QDRANT_COLLECTION=personal_kb

OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=
OPENAI_MODEL=gpt-4o-mini
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

DATA_DIR=data
CHUNK_SIZE=800
CHUNK_OVERLAP=120
RETRIEVER_K=4
```

### 需要理解的配置

| 配置 | 用途 |
| --- | --- |
| LLM_PROVIDER | 切换模型服务商 |
| OLLAMA_BASE_URL | Ollama 本地服务地址 |
| OLLAMA_CHAT_MODEL | Ollama 聊天模型 |
| OLLAMA_EMBEDDING_MODEL | Ollama 向量模型 |
| VECTORSTORE_PROVIDER | 切换向量库实现 |
| QDRANT_PATH | Qdrant 本地持久化目录 |
| QDRANT_COLLECTION | Qdrant collection 名称 |
| OPENAI_API_KEY | 模型 API Key |
| OPENAI_BASE_URL | 自定义模型服务地址 |
| OPENAI_MODEL | 问答模型 |
| OPENAI_EMBEDDING_MODEL | OpenAI 兼容向量模型 |
| DATA_DIR | 文档目录 |
| CHUNK_SIZE | 文档切分大小 |
| CHUNK_OVERLAP | 文档切分重叠大小 |
| RETRIEVER_K | 检索返回数量 |

### 验收标准

换模型、换目录、换切分参数时，不需要修改核心业务代码。

---

## 16. 阶段十三：加入基础测试

### 目标

保证项目后续修改不容易破坏核心功能。

### 测试文件

```text
tests/test_splitter.py
tests/test_sources.py
tests/test_retriever.py
```

### 建议测试内容

1. 文档能被成功切分。
2. chunk 不为空。
3. metadata 能被保留。
4. sources 能正确去重。
5. retriever 返回结果格式正确。

### 运行方式

```bash
pytest
```

### 验收标准

所有测试通过。

---

## 17. 阶段十四：优化回答质量

### 目标

让问答更稳定、更像真实产品。

### 可优化方向

| 问题 | 优化方式 |
| --- | --- |
| 模型幻觉 | Prompt 强制只根据上下文回答 |
| 引用不准 | 答案后固定列出来源 |
| 检索不准 | 调整 chunk_size、k、embedding 模型 |
| 长文档效果差 | 增加 chunk_overlap |
| 答案太啰嗦 | Prompt 限制回答风格 |
| 无关问题也回答 | 加入相关性判断节点 |

### 可加入的判断逻辑

```text
用户问题 + 检索片段 -> 判断是否足够回答
```

如果不足，返回：

```text
我在知识库中没有找到足够相关的信息。
```

### 验收标准

问知识库外的问题时，模型不会胡编。

---

## 18. 阶段十五：整理 README 和学习笔记

### 目标

把项目整理成一个完整的学习案例。

### README 建议结构

```text
项目介绍
功能特性
技术栈
项目结构
安装步骤
环境变量配置
导入知识库
命令行问答
网页问答
LangChain 核心概念
LangGraph 工作流说明
常见问题
后续优化方向
```

### 学习笔记建议文件

```text
docs/langchain-learning-notes.md
```

### 学习笔记建议内容

1. 什么是 RAG。
2. LangChain 的 Document 是什么。
3. Retriever 和 VectorStore 的区别。
4. Chain 和 Graph 的区别。
5. Prompt 为什么重要。
6. 如何避免模型幻觉。
7. 如何调试检索效果。

### 验收标准

别人可以根据 README 从零运行该项目。

---

## 19. 推荐开发节奏

### 7 天版本

| 时间 | 任务 |
| --- | --- |
| 第 1 天 | 项目搭建、依赖安装、文档加载 |
| 第 2 天 | 文本切分、向量库入库 |
| 第 3 天 | Retriever、CLI 问答 |
| 第 4 天 | Prompt 优化、引用来源 |
| 第 5 天 | LangGraph 工作流 |
| 第 6 天 | Streamlit 页面 |
| 第 7 天 | 文件上传、测试、README |

### 两周版本

| 时间 | 任务 |
| --- | --- |
| 第 1 到 2 天 | Python 环境和项目结构 |
| 第 3 到 4 天 | 文档加载和文本切分 |
| 第 5 到 6 天 | Embedding 和 Qdrant |
| 第 7 到 8 天 | Retriever 和基础问答 |
| 第 9 到 10 天 | LangGraph 工作流 |
| 第 11 到 12 天 | Streamlit 页面 |
| 第 13 到 14 天 | 测试、优化、README |

---

## 20. MVP 优先级

第一版不要一开始做得太复杂。

MVP 只需要完成：

```text
读取 data 目录
  ↓
切分文档
  ↓
写入 Qdrant
  ↓
命令行提问
  ↓
返回答案和来源
  ↓
Streamlit 网页问答
```

MVP 完成后，再做：

```text
LangGraph 工作流
文件上传
Streamlit 页面优化
聊天历史
流式输出
测试
README
```

---

## 21. 学习路线总结

| 阶段 | 学到的知识 |
| --- | --- |
| 文档加载 | Document、Loader |
| 文本切分 | TextSplitter |
| 向量化 | Embeddings |
| 知识库存储 | VectorStore、Qdrant Local，了解 Chroma / FAISS 等替代方案 |
| 检索 | Retriever |
| 问答链 | Prompt、LLM、Chain、LCEL |
| 工作流 | LangGraph State、Node、Edge |
| 应用化 | Streamlit 集成 |
| 工程化 | 配置、测试、README |

---

## 22. 建议的第一步

下一步先完成项目最小骨架：

```text
.env.example
.env
config.py
data/
src/
tests/
```

然后从 `src/loaders.py` 开始实现文档加载功能。
