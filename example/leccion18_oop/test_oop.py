# ES: Inyectar otra implementación demuestra composición y polimorfismo.
# EN: Injecting another implementation demonstrates composition and polymorphism.
import unittest
from _oop import Task, TaskService, Notifier
class FakeNotifier(Notifier):
    def send(self, message: str) -> str:
        return "fake:" + message
class CompositionTests(unittest.TestCase):
    def test_service_uses_injected_notifier(self):
        task = Task("Python")
        result = TaskService(FakeNotifier()).complete(task)
        self.assertEqual(result, "fake:Python")
        self.assertTrue(task.completed)
