class File:
    def __init__(self, file_path) -> None:
        self.path: str = file_path;
        self.lines_qt: int = self.count_lines();

    def count_lines(self) -> int:
        with open(self.path, "r") as arq:
            return len(arq.readlines());