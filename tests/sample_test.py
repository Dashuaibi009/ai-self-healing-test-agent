CURRENT_SELECTOR = "button.submit-btn"


def run_test():

    print(f"当前 selector: {CURRENT_SELECTOR}")

    # 模拟测试逻辑

    if CURRENT_SELECTOR == "button.submit-btn":

        print("测试通过")

        return True

    print("测试失败")

    return False