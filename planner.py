"""
Студенческий планировщик — модуль управления задачами.
Демонстрационный код для практической работы по Git/GitHub.
"""

from datetime import date
from dataclasses import dataclass, field
from typing import List


@dataclass
class Task:
    """Задача по учебной дисциплине."""
    title: str
    course: str
    due_date: date
    done: bool = False

    def is_overdue(self) -> bool:
        """Проверяет, просрочена ли задача."""
        return not self.done and self.due_date < date.today()


class StudentPlanner:
    """Планировщик задач студента."""

    def __init__(self) -> None:
        self.tasks: List[Task] = []

    def add_task(self, title: str, course: str, due_date: date) -> Task:
        """Добавляет новую задачу."""
        task = Task(title=title, course=course, due_date=due_date)
        self.tasks.append(task)
        return task

    def complete_task(self, title: str) -> bool:
        """Отмечает задачу выполненной."""
        for task in self.tasks:
            if task.title == title:
                task.done = True
                return True
        return False

    def overdue_tasks(self) -> List[Task]:
        """Возвращает список просроченных задач."""
        return [t for t in self.tasks if t.is_overdue()]

    def tasks_by_course(self, course: str) -> List[Task]:
        """Возвращает задачи по указанной дисциплине."""
        return [t for t in self.tasks if t.course == course]

    def summary(self) -> str:
        """Формирует краткую сводку по задачам."""
        total = len(self.tasks)
        done = sum(1 for t in self.tasks if t.done)
        overdue = len(self.overdue_tasks())
        return (f"Всего задач: {total}, выполнено: {done}, "
                f"просрочено: {overdue}")


if __name__ == "__main__":
    planner = StudentPlanner()
    planner.add_task("Лабораторная работа №1", "Программирование",
                     date(2026, 3, 10))
    planner.add_task("Курсовая работа", "Базы данных",
                     date(2026, 4, 15))
    planner.complete_task("Лабораторная работа №1")
    print(planner.summary())