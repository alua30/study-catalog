materials = []


def add_material(title, subject, file_format):
    material = {"title": title, "subject": subject, "format": file_format}
    materials.append(material)
    return "Қосылды: " + title