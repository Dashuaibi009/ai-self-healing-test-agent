import importlib.util


class RegressionAgent:

    def validate(self, test_file):

        spec = importlib.util.spec_from_file_location(
            "test_module",
            test_file
        )

        test_module = importlib.util.module_from_spec(spec)

        spec.loader.exec_module(test_module)

        result = test_module.run_test()

        return result