class Article:
    def __init__(self, title: str, url: str, source: str):
        self.title = title.strip()
        self.url = url.strip()
        self.source = source.strip()

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "url": self.url,
            "source": self.source
        }

    @staticmethod
    def from_dict(d: dict) -> "Article":
        return Article(
            d.get("title", ""),
            d.get("url", ""),
            d.get("source", "unknown")
        )

    def __repr__(self) -> str:
        return f"Article(title={self.title!r}, source={self.source!r})"
