import catalog

print(catalog.add_material("Git негіздері", "Нұсқаны басқару", "PDF"))
print(catalog.add_material("Python циклдері", "Бағдарламалау", "Видео"))

for item in catalog.materials:
    print(item["title"], "|", item["subject"], "|", item["format"])