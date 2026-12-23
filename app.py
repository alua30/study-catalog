import catalog
import filters


def show(name, items):
    print("\n" + name)
    for item in items:
        print("-", item["title"], "|", item["subject"], "|", item["format"])


print(catalog.add_material("Git негіздері", "Нұсқаны басқару", "PDF"))
print(catalog.add_material("Git тармақтары", "Нұсқаны басқару", "Видео"))
print(catalog.add_material("Python циклдері", "Бағдарламалау", "PDF"))
print(catalog.add_material("HTML кестелері", "Веб-әзірлеу", "Презентация"))
print(catalog.add_material("  git негіздері ", "Нұсқаны басқару", "PDF"))

found = catalog.search_by_title("git")

show("Барлық материал:", catalog.materials)
show("Іздеу (git):", found)
show("Сүзгі (PDF):", filters.filter_materials(catalog.materials, file_format="PDF"))
show("Іздеу (git) + сүзгі (PDF):", filters.filter_materials(found, file_format="PDF"))