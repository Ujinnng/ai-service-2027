"""평가 세트로 RAG 검색 품질(Hit@k)을 측정합니다.

실행 예: python scripts/eval_hit_at_k.py --k 3
"""
import argparse
import json
import os


def load_eval_set(path="docs/eval/questions.jsonl"):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def hit_at_k(collection, eval_set, k=3):
    misses = []
    for item in eval_set:
        res = collection.query(query_texts=[item["question"]], n_results=k)
        sources = [m["source"] for m in res["metadatas"][0]]
        if item["answer_source"] not in sources:
            misses.append((item["question"], item["answer_source"], sources))
    score = 1 - len(misses) / len(eval_set)
    return score, misses


def get_collection():
    # 저장소의 벡터 DB 설정에 맞게 경로·컬렉션 이름을 바꾸세요.
    import chromadb

    client = chromadb.PersistentClient(path=os.getenv("CHROMA_PATH", "chroma_db"))
    return client.get_collection(os.getenv("CHROMA_COLLECTION", "company_docs"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--k", type=int, default=3)
    parser.add_argument("--eval-set", default="docs/eval/questions.jsonl")
    args = parser.parse_args()

    collection = get_collection()
    score, misses = hit_at_k(collection, load_eval_set(args.eval_set), k=args.k)
    print(f"Hit@{args.k} = {score:.2f}")
    for q, answer, got in misses:
        print("놓친 질문:", q, "| 정답:", answer, "| 검색:", got)
