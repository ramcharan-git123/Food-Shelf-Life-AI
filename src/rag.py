from typing import Dict, List, Tuple
import numpy as np
from .embeddings import EmbeddingModel
from .vector_store import FAISSVectorStore
from .data_ingestion import DataIngestion


class RAGEngine:
    """RAG Engine for food shelf-life and storage method queries"""

    def __init__(self, embedding_model: EmbeddingModel, vector_store: FAISSVectorStore):
        self.embedding_model = embedding_model
        self.vector_store = vector_store

    def retrieve(self, query: str, k: int = 5) -> List[Tuple[Dict, float]]:
        query_embedding = self.embedding_model.encode(query)
        results = self.vector_store.search(query_embedding, k=k)
        return results

    def generate_response(
        self,
        query: str,
        food: str = None,
        climate: str = None,
        duration: str = None,
        k: int = 3
    ) -> Dict:

        enhanced_query = self._build_query(query, food, climate, duration)
        retrieved_docs = self.retrieve(enhanced_query, k=k)
        context = self._extract_context(retrieved_docs)

        # Risk
        risk = self._assess_risk(food, climate, duration, context)

        # Shelf life (NEW)
        shelf_life = self._estimate_shelf_life(food, climate)

        # Recommendation
        recommendation = self._generate_recommendation(
            food, climate, duration, context, risk
        )

        # Policy
        policy = self._build_policy_reference(retrieved_docs)

        return {
            "food": food.title() if food else "N/A",
            "climate": climate if climate else "N/A",
            "duration": duration if duration else "N/A",
            "risk": risk,
            "shelf_life": shelf_life,   # ← NEW OUTPUT
            "recommendation": recommendation,
            "policy": policy,
            "retrieved_context": context,
            "query_used": enhanced_query
        }

    def _build_query(self, query: str, food: str = None,
                     climate: str = None, duration: str = None) -> str:
        parts = []
        if food:
            parts.append(f"food item: {food}")
        if climate:
            parts.append(f"climate: {climate}")
        if duration:
            parts.append(f"storage duration: {duration}")
        if query:
            parts.append(query)

        return " ".join(parts) if parts else "food storage shelf life"

    def _extract_context(self, retrieved_docs: List[Tuple[Dict, float]]) -> List[str]:
        return [doc["text"] for doc, score in retrieved_docs]

    def _parse_duration(self, duration: str) -> int:
        try:
            parts = duration.lower().split()
            value = int(parts[0])

            if "day" in duration.lower():
                return value * 24
            elif "hour" in duration.lower():
                return value
            else:
                return value
        except:
            return None

    def _assess_risk(self, food: str, climate: str, duration: str, context: List[str]) -> str:
        if not food or not duration:
            return "MEDIUM"

        duration_hours = self._parse_duration(duration)
        if duration_hours is None:
            return "MEDIUM"

        context_text = " ".join(context).lower()

        if any(word in context_text for word in ["spoil", "bacteria", "dangerous", "unsafe"]):
            if duration_hours > 24:
                return "HIGH"

        if duration_hours > 12:
            return "HIGH"
        elif duration_hours > 6:
            return "MEDIUM"
        else:
            return "LOW"

    # =========================
    # NEW SHELF LIFE FUNCTION
    # =========================
    def _estimate_shelf_life(self, food: str, climate: str) -> str:
        food = food.lower() if food else ""

        if "milk" in food:
            return "24 hours (Refrigerated)"
        elif "rice" in food or "cooked" in food:
            return "12–24 hours"
        elif "bread" in food:
            return "2–3 days"
        elif "meat" in food:
            return "24 hours"
        elif "fruit" in food:
            return "2–5 days"
        elif "vegetable" in food:
            return "2–4 days"
        else:
            return "12–48 hours (General estimate)"

    def _generate_recommendation(
        self, food: str, climate: str, duration: str,
        context: List[str], risk: str
    ) -> str:

        if not context:
            return "Store food in a clean, cool, and sealed environment."

        top_context = context[0]

        if risk == "HIGH":
            return (
                f"🔴 HIGH RISK: {food} stored for {duration} in {climate} climate is unsafe. "
                f"{top_context}. Immediate refrigeration or disposal is recommended."
            )
        elif risk == "MEDIUM":
            return (
                f"🟡 MEDIUM RISK: {food} stored for {duration} in {climate} climate needs caution. "
                f"{top_context}. Consume as soon as possible."
            )
        else:
            return (
                f"🟢 LOW RISK: {food} stored for {duration} in {climate} climate is generally safe. "
                f"{top_context}. Follow standard storage practices."
            )

    def _build_policy_reference(self, retrieved_docs: List[Tuple[Dict, float]]) -> str:
        if not retrieved_docs:
            return "Based on general food safety standards."

        sources = set()
        for doc, score in retrieved_docs:
            if "source" in doc:
                sources.add(doc["source"])

        return f"Based on food safety guidelines from: {', '.join(sources)}"
