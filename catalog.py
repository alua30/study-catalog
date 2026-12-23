materials = []


def add_material(title, subject, file_format):
    title = title.strip()
    material = {"title": title, "subject": subject, "format": file_format}
    materials.append(material)
    return "Қосылды: " + title

def search_by_title(text):
    return [item for item in materials if text.lower() in item["title"].lower()]