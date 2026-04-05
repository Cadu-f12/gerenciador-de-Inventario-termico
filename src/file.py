class File:
    def __init__(self, file_path) -> None:
        self.file_path: str = file_path;
        self.num_lines: int = self.count_lines();

    def count_lines(self) -> int:
        with open(self.file_path, "r") as arq:
            return len(arq.readlines());