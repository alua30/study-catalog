materials = []


def add_material(title, subject, file_format):
    title = title.strip()
    for item in materials:
        if (item["title"].lower() == title.lower()
                and item["subject"] == subject
                and item["format"] == file_format):
            return "Қайталанған материал қосылмады: " + title
    material = {"title": title, "subject": subject, "format": file_format}
    materials.append(material)
    return "Қосылды: " + title


def search_by_title(text):
    return [item for item in materials if text.lower() in item["title"].lower()]