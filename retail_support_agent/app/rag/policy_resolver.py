
from datetime import date


class PolicyResolver:

    def resolve(self, documents, as_of_date=None,
                category=None, tier=None):

        if as_of_date is None:
            as_of_date = date.today()

        elif isinstance(as_of_date, str):
            as_of_date = date.fromisoformat(as_of_date)

        applicable = []

        for doc in documents:
            metadata = doc["metadata"]

            start = date.fromisoformat(metadata["effective_from"])
            end = metadata.get("effective_to")

            if start > as_of_date:
                continue

            if end and date.fromisoformat(end) < as_of_date:
                continue

            categories = metadata.get("scope_categories", "ALL")
            tiers = metadata.get("scope_tiers", "ALL")

            if category and categories not in ("", "ALL"):
                if category not in categories.split(","):
                    continue

            if tier and tiers not in ("", "ALL"):
                if tier not in tiers.split(","):
                    continue

            applicable.append(doc)

        if not applicable:
            return {"status": "not_found", "documents": []}

        # Resolve each policy family separately.
        groups = {}

        for doc in applicable:
            doc_id = doc["metadata"]["doc_id"]
            group = doc_id.split("-")[0]
            groups.setdefault(group, []).append(doc)

        resolved = []

        for group_docs in groups.values():

            # Apply explicit supersession by authority 1 or 2.
            superseded = set()

            for doc in group_docs:
                metadata = doc["metadata"]
                authority = int(metadata["authority_level"])

                if authority in (1, 2):
                    supersedes = metadata.get("supersedes", "")

                    for old_id in supersedes.split(","):
                        if old_id.strip():
                            superseded.add(old_id.strip())

            remaining = [
                doc for doc in group_docs
                if doc["metadata"]["doc_id"] not in superseded
            ]

            # Lower authority number means higher authority.
            highest_authority = min(
                int(doc["metadata"]["authority_level"])
                for doc in remaining
            )

            candidates = [
                doc for doc in remaining
                if int(doc["metadata"]["authority_level"])
                == highest_authority
            ]

            # Later effective date wins within equal authority.
            latest_date = max(
                doc["metadata"]["effective_from"]
                for doc in candidates
            )

            winners = [
                doc for doc in candidates
                if doc["metadata"]["effective_from"] == latest_date
            ]

            unique_doc_ids = {
                doc["metadata"]["doc_id"] for doc in winners
            }

            if len(unique_doc_ids) > 1:
                return {
                    "status": "conflict_flagged",
                    "documents": winners
                }

            resolved.extend(winners)

        return {
            "status": "resolved",
            "documents": resolved
        }
