import sys
from scraper import scrape_wikipedia_headings, scrape_hackernews_titles
from storage import load_articles, save_articles, merge_unique

DATA = "data.json"

def main(argv):
    if len(argv) < 2:
        print("Comenzi: fetch wiki | fetch hn | list | filter")
        return 0

    cmd = argv[1]

    if cmd == "fetch":
        src = argv[2]
        old = load_articles(DATA)

        if src == "wiki":
            url = argv[3]
            limit = int(argv[4]) if len(argv) > 4 else 10
            new = scrape_wikipedia_headings(url, limit)
        elif src == "hn":
            limit = int(argv[3]) if len(argv) > 3 else 10
            new = scrape_hackernews_titles(limit)
        else:
            print("Sursa necunoscuta")
            return 1

        merged = merge_unique(old, new)
        save_articles(DATA, merged)
        print("Articole salvate:", len(merged))

    elif cmd == "list":
        for a in load_articles(DATA):
            print(f"[{a.source}] {a.title}\n{a.url}\n")

    elif cmd == "filter":
        key = argv[2].lower()
        for a in load_articles(DATA):
            if key in a.title.lower():
                print(f"[{a.source}] {a.title}\n{a.url}\n")

    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
