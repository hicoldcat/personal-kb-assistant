from pathlib import Path

from langchain_core.documents import Document
from pypdf import PdfReader

from config import settings


def load_text_file(file_path: Path) -> Document:
    content = file_path.read_text(encoding="utf-8")
    return Document(
        page_content=content,
        metadata={
            "source": str(file_path),
            "filename": file_path.name,
            "suffix": file_path.suffix.lower(),
        },
    )


def load_pdf_file(file_path: Path) -> list[Document]:
    reader = PdfReader(str(file_path))
    documents = []
    for page_index, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if not text.strip():
            continue
        documents.append(
            Document(
                page_content=text,
                metadata={
                    "source": str(file_path),
                    "filename": file_path.name,
                    "suffix": file_path.suffix.lower(),
                    "page": page_index,
                },
            )
        )
    return documents


def load_text_documents(data_dir: str = "data") -> list[Document]:
    documents = []
    data_path = Path(data_dir)

    if not data_path.exists():
        raise FileNotFoundError(f"数据目录不存在: {data_dir}")

    supported_suffixes = {".txt", ".md", ".pdf"}

    for file_path in data_path.rglob("*"):
        if not file_path.is_file():
            continue

        suffix = file_path.suffix.lower()

        if suffix not in supported_suffixes:
            continue

        if suffix in {".txt", ".md"}:
            documents.append(load_text_file(file_path))
            continue

        if suffix == ".pdf":
            documents.extend(load_pdf_file(file_path))
            continue

    return documents


if __name__ == "__main__":
    docs = load_text_documents(settings.data_dir)

    print(f"读取到 {len(docs)} 个文档")

    # for index, doc in enumerate(docs, start=1):
    #     print("-" * 40)
    #     print(f"文档 {index}")
    #     print(f"文件名: {doc.metadata['filename']}")
    #     print(f"路径: {doc.metadata['source']}")
    #     print(f"内容预览: {doc.page_content[:100]}")
