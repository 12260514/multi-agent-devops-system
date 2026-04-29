from core.agent_orchestrator import AgentOrchestrator

if __name__ == "__main__":
    # 初始化调度中心
    orchestrator = AgentOrchestrator()

    # 执行全链路自动化流程（示例代码路径）
    target_code_path = "./tests/sample_code/demo.py"
    result = orchestrator.run_full_pipeline(target_code_path)

    # 输出执行结果摘要
    print("\n=== 执行结果摘要 ===")
    print(f"静态分析完成：{len(result['static_analysis']['fix_suggestions'])} 条修复建议")
    print(f"测试用例生成：{result['test_generation']['status']}")
    print(f"运维排障结果：{result['ops_troubleshoot']['repair_result']['repair_status']}")