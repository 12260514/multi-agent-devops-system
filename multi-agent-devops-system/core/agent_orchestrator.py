import yaml
from agents.static_analysis_agent import StaticAnalysisAgent
from agents.test_generation_agent import TestGenerationAgent
from agents.ops_troubleshoot_agent import OpsTroubleshootAgent
from core.llm_client import LLMClient

class AgentOrchestrator:
    def __init__(self, config_path="config/settings.yaml"):
        with open(config_path, "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)
        self.llm_client = LLMClient(self.config)
        self.init_agents()

    def init_agents(self):
        """初始化所有Agent"""
        self.static_agent = StaticAnalysisAgent(self.config, self.llm_client)
        self.test_agent = TestGenerationAgent(self.config, self.llm_client)
        self.ops_agent = OpsTroubleshootAgent(self.config, self.llm_client)

    def run_full_pipeline(self, code_path):
        """执行开发-测试-运维全链路自动化流程"""
        print("=== 启动多Agent DevOps全流程 ===")
        
        # 1. 静态分析Agent
        static_result = self.static_agent.execute()

        # 2. 测试生成Agent
        test_result = self.test_agent.execute(code_path)

        # 3. 运维排障Agent（可定时/触发式运行）
        ops_result = self.ops_agent.execute()

        print("=== 全流程执行完成 ===")
        return {
            "static_analysis": static_result,
            "test_generation": test_result,
            "ops_troubleshoot": ops_result
        }