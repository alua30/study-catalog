def filter_materials(items, subject=None, file_format=None):
    result = []
    for item in items:
        if subject and item["subject"] != subject:
            continue
        if file_format and item["format"] != file_format:
            continue
        result.append(item)
    return result