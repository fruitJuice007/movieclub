# === Stage 17: История изменений ===
# Project: MovieClub
class Movie:
    def __init__(self, title, director, year, genre):
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre
        self.changelog = []

    def log_change(self, field, old_value, new_value, timestamp=None):
        if timestamp is None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = {"timestamp": timestamp, "field": field, "old_value": old_value, "new_value": new_value}
        self.changelog.append(entry)

    def get_changelog(self):
        return self.changelog

    def print_changelog(self):
        if not self.changelog:
            print("История изменений пуста.")
            return
        print(f"История изменений для фильма «{self.title}»:")
        for entry in self.changelog:
            print(f"  [{entry['timestamp']}] {entry['field']}: {entry['old_value']} -> {entry['new_value']}")
