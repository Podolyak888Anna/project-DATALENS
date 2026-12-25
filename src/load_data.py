def load_rows(path="data/source.csv"):
    data = []
    with open(path, encoding="utf-8", errors="ignore") as f:
        lines = f.read().splitlines()
    if not lines:
        return data

    head = lines[0].split(",")

    for line in lines[1:]:
        if not line.strip():
            continue
        values = line.split(",")
        record = {}
        for i in range(len(head)):
            if i < len(values):
                record[head[i]] = values[i].strip()
            else:
                record[head[i]] = ""
        data.append(record)
    return data


if __name__ == "__main__":
    rows = load_rows()
    print("Строк прочитано:", len(rows))
    print("Заголовки:", list(rows[0].keys()))
    print("Первая строка:", rows[0]) 