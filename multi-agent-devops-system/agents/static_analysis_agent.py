import subprocess
from pylint.lint import pylinter
from utils.code_scanner import scan_security_issues
from core.llm_client import LLMClient

class StaticAnalysisAgent:
    def __init__(self, config, llm_client: LLMClient):
        self.config = config["agents"]["static_analysis"]
        self.llm = llm_client

    def run_pylint(self):
        """运行Pylint进行代码规范扫描"""
        scan_dir = self.config["scan_dir"]
        result = subprocess.run(
            ["pylint", scan_dir, "--recursive=yes", "--output-format=json"],
            capture_output=True, text=True
        )
        return result.stdout

    def run_security_scan(self):
        """运行Bandit安全漏洞扫描"""
        return scan_security_issues(self.config["scan_dir"])

    def generate_fix_suggestions(self, lint_report, security_report):
        """基于扫描结果，生成结构化修复建议"""
        prompt = f"""
        你是资深Python代码审查专家，请基于以下扫描报告，生成结构化修复建议：
        1. 列出所有技术债、规范问题和安全漏洞
        2. 给出优先级分级（高/中/低）
        3. 提供可直接执行的修复代码示例

        Pylint报告：{lint_report}
        安全扫描报告：{security_report}
        """
        messages = [{"role": "user", "content": prompt}]
        return self.llm.chat(messages)

    def execute(self):
        print("[StaticAnalysisAgent] 开始代码扫描...")
        lint_result = self.run_pylint()
        security_result = self.run_security_scan()
        suggestions = self.generate_fix_suggestions(lint_result, security_result)
        print("[StaticAnalysisAgent] 扫描完成，修复建议已生成")
        return {
            "lint_report": lint_result,
            "security_report": security_result,
            "fix_suggestions": suggestions
        }