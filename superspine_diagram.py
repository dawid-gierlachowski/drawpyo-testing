import yaml
import drawpyo
from pages import build_overview_page, build_as_detail_page


def load_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


def main():
    cfg  = load_yaml("config.yaml")
    data = load_yaml("network_data.yaml")

    superspine_data  = data["superspines"]
    as_groups        = data["autonomous_systems"]
    show_superspines = cfg["topology"]["superspines"]

    file = drawpyo.File()
    file.file_path = cfg["output"]["file_path"]
    file.file_name = cfg["output"]["file_name"]

    if cfg["pages"]["overview"]:
        build_overview_page(file, superspine_data, as_groups, show_superspines, cfg["layout"]["overview"])

    if cfg["pages"]["as_detail"]:
        for group in as_groups:
            build_as_detail_page(file, group, superspine_data, show_superspines, cfg["layout"]["as_detail"])

    file.write()
    print(f"Diagram written to {file.file_path}\\{file.file_name}")


if __name__ == "__main__":
    main()
