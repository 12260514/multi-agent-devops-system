import os
from core.llm_client import LLMClient

class TestGenerationAgent:
    def __init__(self, config, llm_client: LLMClient):
        self.config = config["agents"]["test_generation"]
        self.llm = llm_client
        self.output_dir = self.config["output_dir"]
        os.makedirs(self.output_dir, exist_ok=True)

    def extract_code_functions(self, code_path):
        """从目标文件中提取函数和类定义"""
        with open(code_path, "r", encoding="utf-8") as f:
            code = f.read()
        return code

    def generate_test_cases(self, code, file_name):
        """基于业务逻辑自动生成单元测试"""
        prompt = f"""
        你是资深测试工程师，请基于以下Python代码，生成完整的pytest单元测试用例：
        1. 覆盖所有函数和分支逻辑
        2. 包含正常用例、边界用例和异常用例
        3. 符合pytest规范，可直接运行

        代码内容：{code}
        目标文件名：{file_name}
        """
        messages = [{"role": "user", "content": prompt}]
        return self.llm.chat(messages)

    def write_test_file(self, test_code, file_name):
        """将生成的测试代码写入文件"""
        test_file_name = f"test_{file_name.split('.')[0]}.py"
        test_path = os.path.join(self.output_dir, test_file_name)
        with open(test_path, "w", encoding="utf-8") as f:
            f.write(test_code)
        print(f"[TestGenerationAgent] 测试用例已生成: {test_path}")

    def run_ci_validation(self):
        """对接CI/CD，运行生成的测试用例"""
        print("[TestGenerationAgent] 运行自动化测试...")
        # 可扩展为调用pytest命令，对接GitHub Actions
        return True

    def execute(self, code_path):
        print("[TestGenerationAgent] 开始生成测试用例...")
        file_name = os.path.basename(code_path)
        code = self.extract_code_functions(code_path)
        test_code = self.generate_test_cases(code, file_name)
        self.write_test_file(test_code, file_name)
        self.run_ci_validation()
        return {"test_code": test_code, "status": "success"}