
from .index import InvertedIndex
from .tokenizer import tokenize


class BooleanQueryEngine:
    def __init__(self, index: InvertedIndex):
        self.index = index

    def _get_doc_ids_for_term(self, term: str) -> set[int]:
        tokens = tokenize(term)
        if not tokens:
            return set()
        # Union over any tokens generated from term string
        docs: set[int] = set()
        for t in tokens:
            docs.update(self.index.get_postings(t).keys())
        return docs

    def search_and(self, terms: list[str]) -> set[int]:
        """Returns documents that match ALL specified terms."""
        if not terms:
            return set()

        result: set[int] = set()
        first = True

        for term in terms:
            matching = self._get_doc_ids_for_term(term)
            if first:
                result = matching
                first = False
            else:
                result = result.intersection(matching)

            if not result:
                break

        return result

    def search_or(self, terms: list[str]) -> set[int]:
        """Returns documents that match AT LEAST ONE specified term."""
        result: set[int] = set()
        for term in terms:
            result.update(self._get_doc_ids_for_term(term))
        return result

    def search_not(self, positive_terms: list[str], negative_terms: list[str]) -> set[int]:
        """Returns documents that match positive terms while excluding negative terms."""
        positive_docs = self.search_or(positive_terms) if positive_terms else set(self.index.documents.keys())
        negative_docs = self.search_or(negative_terms) if negative_terms else set()
        return positive_docs - negative_docs
