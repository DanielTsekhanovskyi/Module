def read_data(file_path: str) -> list[dict]:
    """«читуЇ дан≥ з файлу та повертаЇ список словник≥в."""
    data = []
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.strip().split(',')
            if len(parts) == 3:
                country = parts[0].strip()
                area = float(parts[1].strip())
                population = int(parts[2].strip())
                data.append({"country": country, "area": area, "population": population})
    return data

def sort_by_area(data: list[dict], reverse: bool = False) -> list[dict]:
    """—ортуЇ дан≥ за площею."""
    return sorted(data, key=lambda x: x['area'], reverse=reverse)

def sort_by_population(data: list[dict], reverse: bool = False) -> list[dict]:
    """—ортуЇ дан≥ за к≥льк≥стю населенн€."""
    return sorted(data, key=lambda x: x['population'], reverse=reverse)