from llm_task_builder.rag import SimpleRAGMemory


def test_rag_add_and_search(tmp_path):
    store = tmp_path / "rag_store.json"
    memory = SimpleRAGMemory(store)
    memory.add("hello world")
    memory.add("another hello")
    results = memory.search("hello", limit=2)
    assert len(results) == 2
    assert "hello" in results[0].lower()