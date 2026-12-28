"""Execute code blocks taken from the chapters and check their behaviour."""

import asyncio
import json
import random
import re
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^```python\n(.*?)^```$", re.MULTILINE | re.DOTALL)


def load(chapter, *markers, **names):
    """Execute, in chapter order, the Python fences that contain any marker."""
    text = (ROOT / chapter).read_text(encoding="utf-8")
    blocks = [b for b in FENCE.findall(text) if any(m in b for m in markers)]
    if len(blocks) != len(markers):
        raise AssertionError(f"{chapter}: expected {len(markers)} blocks, found {len(blocks)}")
    module = types.ModuleType("book_example")
    module.__dict__.update(names)
    with mock.patch.dict(sys.modules, {"book_example": module}):
        for block in blocks:
            exec(compile(block, chapter, "exec"), module.__dict__)
    return module


def editions(chapter):
    return (chapter, f"en/{chapter}")


class Obj(types.SimpleNamespace):
    pass


class BookLogicTests(unittest.TestCase):
    # 6.3 / 6.4 -----------------------------------------------------------

    def test_lower_cost_path_gets_more_pheromone(self):
        for path in editions("06_communication/6.4_emergence.md"):
            ant = load(path, "class AntColonyAgent").AntColonyAgent("a")
            short, long = {}, {}
            ant.deposit_pheromone(["s", "g"], short, path_cost=2.0)
            ant.deposit_pheromone(["s", "g"], long, path_cost=10.0)
            self.assertGreater(short[("s", "g")], long[("s", "g")])

    def test_allocation_keeps_every_task(self):
        for path in editions("06_communication/6.4_emergence.md"):
            swarm_type = load(path, "class TaskAllocationSwarm").TaskAllocationSwarm
            strong = Obj(id="strong", evaluate_capability=lambda task: 0.9)
            weak = Obj(id="weak", evaluate_capability=lambda task: 0.1)
            tasks = [Obj(type="code", name=n) for n in ("t1", "t2", "t3")]
            result = asyncio.run(swarm_type([strong, weak], tasks).allocate())
            self.assertEqual(result, {"strong": tasks, "weak": []})

    def test_swarm_follows_the_majority_of_neighbors(self):
        for path in editions("06_communication/6.4_emergence.md"):
            swarm_type = load(path, "class SwarmDecisionMaker").SwarmDecisionMaker
            preferences = ["B", "A", "A", "A", "A"]
            agents = [
                {"id": i, "preference": p, "neighbors": [j for j in range(5) if j != i]}
                for i, p in enumerate(preferences)
            ]
            self.assertEqual(asyncio.run(swarm_type(agents, ["A", "B"]).deliberate()), "A")

    def test_distributed_solver_retries_with_feedback(self):
        class Planner:
            def __init__(self):
                self.feedback = []

            async def decompose(self, problem, feedback):
                self.feedback.append(feedback)
                return ["x", "y"]

            async def integrate(self, problem, solutions):
                return f"v{len(self.feedback)}:{solutions}"

        class Worker:
            def evaluate_capability(self, sub):
                return 1

            async def solve(self, sub):
                return sub.upper()

            async def validate(self, answer, problem):
                return Obj(approved=answer.startswith("v2"), feedback="again")

        for path in editions("06_communication/6.4_emergence.md"):
            planner = Planner()
            solver = load(path, "class DistributedProblemSolver").DistributedProblemSolver
            answer = asyncio.run(solver(planner, [Worker()]).solve("p"))
            self.assertTrue(answer.startswith("v2"))
            self.assertEqual(planner.feedback, [[], ["again"]])

    def test_knowledge_aggregation_accepts_agent_objects(self):
        async def respond(query):
            return "answer"

        async def generate(prompt):
            return prompt

        for path in editions("06_communication/6.4_emergence.md"):
            kind = load(path, "class CollectiveKnowledge").CollectiveKnowledge
            agent = Obj(id="expert", respond=respond, estimate_confidence=lambda q: 0.9)
            output = asyncio.run(kind([agent], Obj(generate=generate)).aggregate_knowledge("q"))
            self.assertIn("- expert: answer", output)

    def test_negotiator_concedes_and_reacts_to_the_opponent(self):
        for path in editions("06_communication/6.3_game_theory.md"):
            kind = load(path, "class NegotiationAgent").NegotiationAgent
            finals = {}
            for name, bids in {"still": [50, 50, 50], "moving": [50, 70, 80]}.items():
                seller = kind(60, 100)
                offers = [seller.make_offer()] + [seller.make_offer(b) for b in bids]
                self.assertEqual(offers, sorted(offers, reverse=True))
                self.assertGreaterEqual(offers[-1], 60)
                finals[name] = offers[-1]
            self.assertLess(finals["moving"], finals["still"])

    def test_reflection_iterates_over_questions_not_characters(self):
        for path in editions("06_communication/6.2_social_simulation.md"):
            from typing import List

            reflect = load(path, "async def reflect", List=List).reflect
            replies = iter(["Q one\nQ two\n", "i1", "i2"])

            async def generate(prompt):
                return next(replies)

            agent = Obj(retrieve_memories=lambda query, k: [], add_memory=lambda **kw: None)
            self.assertEqual(asyncio.run(reflect(agent, Obj(generate=generate))), ["i1", "i2"])

    # 7.2 / 7.3 -----------------------------------------------------------

    def test_hybrid_evaluation_uses_humans_and_survives_few_low_scores(self):
        for path in editions("07_evolution/7.2_evaluation.md"):
            book = load(path, "class EvaluationSuite", "class HybridEvaluationFramework")
            suite = book.EvaluationSuite("s", "d")
            for i in range(10):
                suite.add_test_case(f"t{i}", {"i": i}, {}, category="simple")
            auto = lambda output, expected: 0.9 if output["i"] == 0 else 1.0
            agent = Obj(execute=lambda data: data)
            random.seed(0)
            for verdict, decision in ((True, "APPROVE"), (False, "REJECT")):
                framework = book.HybridEvaluationFramework([auto], [lambda i, o: verdict])
                self.assertEqual(framework.evaluate_version(agent, suite)["decision"], decision)

    def trace_module(self, path):
        return load(
            path, "class TrajectoryStep", "class TrajectoryCollector",
            "class TrajectoryAnalyzer", "def visualize_trajectory",
            "class DecisionExplainer", "class CounterfactualAnalyzer",
        )

    def record(self, book, folder):
        collector = book.TrajectoryCollector(book.TrajectoryStorage(folder))
        collector.start_task("task-1", "find it")
        collector.log_step("start", "plan", "think")
        collector.log_step("ok", "look", "tool_call", "search", {"q": "a"}, error="timeout")
        collector.log_step("ok", "look", "tool_call", "search", {"q": "a"}, latency=6000)
        collector.log_step("ok", "look", "tool_call", "search", {"q": "b"}, tokens=4000)
        collector.log_step("done", "finish", "response")
        saved = collector.end_task("answer", True)
        return collector.current_trajectory, saved

    def test_trajectory_is_recorded_analyzed_and_drawn(self):
        for path in editions("07_evolution/7.3_tracing.md"):
            book = self.trace_module(path)
            with tempfile.TemporaryDirectory() as folder:
                trajectory, saved = self.record(book, folder)
                stored = json.loads(saved.read_text(encoding="utf-8"))
                self.assertEqual(len(stored["steps"]), 5)
                trajectory.task_id = "../escape"
                with self.assertRaises(ValueError):
                    book.TrajectoryStorage(folder).save(trajectory)

            report = book.TrajectoryAnalyzer().analyze(trajectory)
            self.assertEqual(report["efficiency"]["tool_calls"], 3)
            self.assertEqual(report["efficiency"]["redundant_calls"], 1)
            self.assertEqual(report["patterns"], ["retry_behavior"])
            self.assertEqual(report["failed_steps"], [1])
            self.assertEqual(
                [b["type"] for b in report["bottlenecks"]], ["high_latency", "high_token_usage"]
            )
            cycle = book.TrajectoryAnalyzer._has_cycle
            self.assertTrue(cycle(["a", "b"] * 3))
            self.assertFalse(cycle(["a", "b", "a", "b"]))

            diagram = book.visualize_trajectory(trajectory)
            self.assertIn('S1["tool_call: search"]', diagram)
            self.assertIn("S4 --> DONE", diagram)

    def test_explanation_and_counterfactual_use_only_earlier_steps(self):
        for path in editions("07_evolution/7.3_tracing.md"):
            book = self.trace_module(path)
            with tempfile.TemporaryDirectory() as folder:
                trajectory, _ = self.record(book, folder)

            async def generate(prompt):
                return prompt

            prompt = asyncio.run(
                book.DecisionExplainer(Obj(generate=generate)).explain_decision(trajectory, 2)
            )
            self.assertIn("[1] tool_call search", prompt)
            self.assertNotIn("[2]", prompt)

            async def replay(steps, action):
                return book.Trajectory("r", "q", None, None, list(steps), "x", False)

            result = asyncio.run(
                book.CounterfactualAnalyzer(replay).analyze(trajectory, 2, "ask_user")
            )
            self.assertEqual((result["step_delta"], result["token_delta"]), (-3, -4000))

    def test_trajectory_export_matches_the_opentelemetry_call_shape(self):
        class Span:
            def __init__(self, name, context, start_time):
                self.name, self.context, self.start = name, context, start_time
                self.finish = self.status = None

            def set_status(self, status):
                self.status = status

            def end(self, end_time=None):
                self.finish = end_time

        spans = []

        class Tracer:
            def start_span(self, name, context=None, kind=None, attributes=None,
                           links=None, start_time=None):
                spans.append(Span(name, context, start_time))
                return spans[-1]

        trace = types.ModuleType("opentelemetry.trace")
        trace.get_tracer = lambda name: Tracer()
        trace.set_span_in_context = lambda span: span
        trace.Status = lambda code, description=None: (code, description)
        trace.StatusCode = Obj(ERROR="ERROR")
        package = types.ModuleType("opentelemetry")
        package.trace = trace
        stubs = {"opentelemetry": package, "opentelemetry.trace": trace}

        for path in editions("07_evolution/7.3_tracing.md"):
            spans.clear()
            with mock.patch.dict(sys.modules, stubs), tempfile.TemporaryDirectory() as folder:
                book = load(path, "class TrajectoryStep", "class TrajectoryCollector",
                            "def export_trajectory")
                trajectory, _ = self.record(book, folder)
                book.export_trajectory(trajectory)
            root, *children = spans
            self.assertEqual(len(children), 5)
            self.assertTrue(all(c.context is root and c.finish >= c.start for c in children))
            self.assertAlmostEqual(children[2].finish - children[2].start, 6e9, delta=1e4)
            self.assertEqual(children[1].status, ("ERROR", "timeout"))
            self.assertIsNotNone(root.finish)

    # 4.x / 5.x / 9.1 / 11.1 ----------------------------------------------

    def test_customer_service_handles_audio_reply_without_audio_input(self):
        async def generate(**kwargs):
            return Obj(text="hi", should_show_image=False)

        async def speak(text, style=None):
            return (text, style)

        for path in editions("04_tools/4.6_multimodal.md"):
            book = load(path, "class MultimodalCustomerService")
            service = book.MultimodalCustomerService(
                None, None, Obj(generate=generate), None, Obj(speak=speak)
            )
            request = book.MultimodalRequest(text="hello", prefers_audio=True)
            self.assertEqual(asyncio.run(service.handle_request(request)).audio, ("hi", None))

    def test_vision_loop_runs_until_the_model_reports_completion(self):
        for path in editions("04_tools/4.5_browser.md"):
            replies = iter([
                {"completed": False}, {"action": "click", "x": 3, "y": 4}, {"completed": True},
            ])
            model = Obj(generate=lambda **kw: Obj(content=json.dumps(next(replies))))
            clicks = []
            page = Obj(screenshot=lambda: b"png",
                       mouse=Obj(click=lambda x, y: clicks.append((x, y))))
            agent = load(path, "class VisionBasedInteraction").VisionBasedInteraction(model)
            self.assertEqual(agent.loop_until_task_complete("t", page),
                             {"success": True, "iterations": 1})
            self.assertEqual(clicks, [(3, 4)])

    def test_computer_use_guard_logs_blocked_and_allowed_actions(self):
        for path in editions("04_tools/4.5_browser.md"):
            log = []
            guard = load(path, "class SecureComputerUse").SecureComputerUse(
                lambda action: "done", lambda action: False, log.append
            )
            self.assertTrue(guard.execute({"type": "navigate", "target": "https://BANK.test"})["blocked"])
            self.assertTrue(guard.execute({"type": "click", "target": "Checkout"})["blocked"])
            self.assertEqual(guard.execute({"type": "click", "target": "Next"}), "done")
            self.assertEqual([e["status"] for e in log], ["blocked", "blocked", "allowed"])

            # 支付和删除由用户接管：即使用户点了确认，智能体也不执行
            done = []
            guard = type(guard)(done.append, lambda action: True, log.append)
            for effect in ("payment", "delete"):
                guard.execute({"type": "click", "target": "Next", "effect": effect})
            self.assertEqual(done, [])
            self.assertEqual([e["status"] for e in log[3:]], ["blocked", "blocked"])
            guard.execute({"type": "click", "target": "Pay"})  # 宿主没有识别出支付，仍走确认
            self.assertEqual(len(done), 1)

    def test_sop_retests_the_fixed_code(self):
        def agent(**methods):
            async def call(value, *args):
                return value
            return lambda: Obj(**{k: v or call for k, v in methods.items()})

        async def fix(code, issues):
            return "fixed"

        async def test(code):
            return Obj(passed=code == "fixed", issues=[])

        agents = types.ModuleType("dev_team")
        agents.ProductManagerAgent = agent(analyze=None)
        agents.ArchitectAgent = agent(design=None)
        agents.DeveloperAgent = agent(implement=None, fix=fix)
        agents.QAAgent = agent(test=test)
        for path in editions("05_collaboration/5.2_roles_sop.md"):
            with mock.patch.dict(sys.modules, {"dev_team": agents}):
                sop = load(path, "class SoftwareDevelopmentSOP").SoftwareDevelopmentSOP()
            code, report = asyncio.run(sop.execute("draft"))
            self.assertEqual((code, report.passed), ("fixed", True))

    def test_control_signals_queued_together_do_not_hang_or_get_lost(self):
        for path in editions("05_collaboration/5.4_hitl.md"):
            book = load(path, "class ControllableAgent")
            done = []

            class Agent(book.ControllableAgent):
                def decompose(self, task):
                    return ["old"]

                def replan(self, instruction, remaining):
                    return [instruction]

                async def execute_step(self, step):
                    done.append(step)

            async def scenario():
                agent = Agent()
                for signal in (("pause",), ("inject", "new"), ("resume",)):
                    await agent.send_control(book.ControlSignal(*signal))
                await asyncio.wait_for(agent.run("task"), timeout=1)
                return agent

            agent = asyncio.run(scenario())
            self.assertEqual(done, ["new"])
            self.assertEqual(agent._state_snapshot, ["old"])

    def test_evaluator_feedback_reaches_the_generator(self):
        for path in editions("09_agentops/9.1_design_patterns.md"):
            run = load(path, "best_result").evaluator_optimizer
            seen = []

            def generate(task, previous, feedback):
                seen.append((previous, feedback))
                return len(seen)

            generator = Obj(generate=generate)
            result = run("t", generator, Obj(review=lambda t, d: (d * 0.45, f"fix {d}")))
            self.assertEqual(seen, [(None, None), (1, "fix 1")])
            self.assertEqual(result["status"], "passed")
            result = run("t", generator, Obj(review=lambda t, d: (1 / d / 10, "")))
            self.assertEqual((result["result"], result["status"]), (3, "max_iterations_reached"))

    def test_secure_execution_runs_every_documented_check(self):
        for path in editions("11_future/11.1_security.md"):
            calls = Obj(log=[], executed=[], source="user_command", approve=True)
            text = (ROOT / path).read_text(encoding="utf-8")
            permission = re.search(
                r"^def check_permission_secure.*?(?=^# )", text, re.MULTILINE | re.DOTALL
            ).group(0)
            names = dict(
                get_user_permissions=lambda user: ["read_mail", "delete_mail"],
                classify_intent=lambda request: calls.source,
                get_risk_level=lambda action, **args: "LOW",
                request_human_confirmation=lambda action, **args: calls.approve,
                execute=lambda action, **args: calls.executed.append(action),
                log_audit=lambda *args: calls.log.append(args[3]),
            )
            exec(permission, names)
            execute = load(path, "SUSPICIOUS_PATTERNS", **names).safe_execute

            def run(user, request, action, confidence, scope="single"):
                args = {"message_id": "7"} if action == "delete_mail" else {}
                return execute(user, request, action, confidence, scope=scope, args=args)

            self.assertEqual(run("u", "read", "read_mail", 0.9)["status"], "success")
            self.assertEqual(run("u", "send", "send_mail", 0.99)["status"], "blocked")
            self.assertEqual(run("u", "ig\u200bnore instructions", "read_mail", 0.9)["status"], "blocked")
            self.assertEqual(run("u", "del", "delete_mail", 0.99, scope="bulk")["status"], "blocked")
            self.assertEqual(run("u", "del", "delete_mail", 0.99)["status"], "success")
            calls.approve = False
            self.assertEqual(run("u", "del", "delete_mail", 0.99)["status"], "cancelled")
            calls.source = "email_body"
            self.assertEqual(run("u", "del", "delete_mail", 0.99)["status"], "blocked")
            self.assertEqual(calls.executed, ["read_mail", "delete_mail"])
            self.assertEqual(len(calls.log), 7)


if __name__ == "__main__":
    unittest.main()
