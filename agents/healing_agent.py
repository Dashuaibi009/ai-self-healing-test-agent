class HealingAgent:

    def heal_selector(self, file_path, old_selector, new_selector):

        with open(file_path, "r", encoding="utf-8") as f:

            content = f.read()

        updated_content = content.replace(
            old_selector,
            new_selector
        )

        with open(file_path, "w", encoding="utf-8") as f:

            f.write(updated_content)

        print("Selector 已自动修复")