def individual_data(item: dict) -> dict:
    
    # Normaliza un dict de post/libro a la forma esperada por la API.
    
    return {
        "id": item.get("id"),
        "title": item.get("title"),
        "author": item.get("author"),
        "content": item.get("content"),
        "created_at": item.get("created_at"),
        "published_at": item.get("published_at"),
        "published": item.get("published", False)
    }

def all_tasks(data_list):
    
    return [individual_data(data) for data in data_list]
