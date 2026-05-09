from agents.failure_agent import FailureAnalysisAgent
from agents.healing_agent import HealingAgent
from agents.regression_agent import RegressionAgent

TEST_FILE = "tests/login_test.py"

OLD_SELECTOR = "button.login-btn"

error_log = """
NoSuchElementException:
button.login-btn not found
"""

# Step 1: AI 分析
failure_agent = FailureAnalysisAgent()

new_selector = failure_agent.analyze(error_log)

print("\nAI 返回新 selector:")
print(new_selector)

# Step 2: 自动修复
healing_agent = HealingAgent()

healing_agent.heal_selector(
    TEST_FILE,
    OLD_SELECTOR,
    new_selector
)

print("\nSelector 自动修复完成")

# Step 3: 回归验证
regression_agent = RegressionAgent()

result = regression_agent.validate(TEST_FILE)

print("\n回归验证结果:")

if result:

    print("修复成功")

else:

    print("修复失败")