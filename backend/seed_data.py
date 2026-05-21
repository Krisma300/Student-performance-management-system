"""初始数据脚本 - 创建默认管理员和测试数据"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from datetime import date
from app.database import SessionLocal, init_db
from app.models.user import User
from app.models.class_info import ClassInfo
from app.models.student import Student
from app.models.teacher import Teacher
from app.models.course import Course
from app.models.grade import Grade
from app.models.enrollment import Enrollment
from app.core.security import hash_password


def seed():
    """初始化数据"""
    print("正在初始化数据库...")
    init_db()

    db = SessionLocal()
    try:
        # 检查是否已有数据
        if db.query(User).first():
            print("数据库已有数据，跳过初始化")
            return

        # === 1. 创建默认用户 ===
        users = [
            User(
                username="admin",
                password_hash=hash_password("admin123"),
                real_name="系统管理员",
                role="admin",
                phone="13800000000",
                email="admin@school.edu.cn",
                status=1,
            ),
            User(
                username="teacher001",
                password_hash=hash_password("teacher123"),
                real_name="张教授",
                role="teacher",
                phone="13800000001",
                email="zhang@school.edu.cn",
                status=1,
            ),
            User(
                username="teacher002",
                password_hash=hash_password("teacher123"),
                real_name="李教授",
                role="teacher",
                phone="13800000002",
                email="li@school.edu.cn",
                status=1,
            ),
            User(
                username="student001",
                password_hash=hash_password("student123"),
                real_name="王同学",
                role="student",
                phone="13900000001",
                email="wang@student.edu.cn",
                status=1,
            ),
            User(
                username="student002",
                password_hash=hash_password("student123"),
                real_name="赵同学",
                role="student",
                phone="13900000002",
                email="zhao@student.edu.cn",
                status=1,
            ),
            User(
                username="student003",
                password_hash=hash_password("student123"),
                real_name="陈同学",
                role="student",
                phone="13900000003",
                email="chen@student.edu.cn",
                status=1,
            ),
        ]
        db.add_all(users)
        db.flush()
        print(f"创建用户: {len(users)} 个")

        # === 2. 创建班级 ===
        classes = [
            ClassInfo(class_name="计算机科学与技术2023级1班", major="计算机科学与技术",
                      department="计算机学院", grade_year=2023, student_count=30),
            ClassInfo(class_name="软件工程2023级1班", major="软件工程",
                      department="计算机学院", grade_year=2023, student_count=28),
            ClassInfo(class_name="数据科学2024级1班", major="数据科学",
                      department="计算机学院", grade_year=2024, student_count=25),
        ]
        db.add_all(classes)
        db.flush()
        print(f"创建班级: {len(classes)} 个")

        # === 3. 创建教师 ===
        teachers = [
            Teacher(user_id=2, teacher_no="T001", name="张教授", title="教授",
                    phone="13800000001", email="zhang@school.edu.cn", department="计算机学院"),
            Teacher(user_id=3, teacher_no="T002", name="李教授", title="副教授",
                    phone="13800000002", email="li@school.edu.cn", department="计算机学院"),
        ]
        db.add_all(teachers)
        db.flush()
        print(f"创建教师: {len(teachers)} 个")

        # === 4. 创建学生 ===
        students = [
            Student(user_id=4, student_no="2023001001", name="王同学", gender="男",
                    age=20, phone="13900000001", email="wang@student.edu.cn",
                    class_id=1, enrollment_date=date(2023, 9, 1)),
            Student(user_id=5, student_no="2023001002", name="赵同学", gender="女",
                    age=19, phone="13900000002", email="zhao@student.edu.cn",
                    class_id=1, enrollment_date=date(2023, 9, 1)),
            Student(user_id=6, student_no="2023002001", name="陈同学", gender="男",
                    age=20, phone="13900000003", email="chen@student.edu.cn",
                    class_id=2, enrollment_date=date(2023, 9, 1)),
        ]
        db.add_all(students)
        db.flush()
        print(f"创建学生: {len(students)} 个")

        # === 5. 创建课程 ===
        courses = [
            Course(course_no="CS101", course_name="数据结构", credit=4.0,
                   semester="2024-2025-1", teacher_id=1, description="学习基本数据结构与算法"),
            Course(course_no="CS102", course_name="操作系统", credit=3.5,
                   semester="2024-2025-1", teacher_id=1, description="学习操作系统原理"),
            Course(course_no="CS201", course_name="数据库原理", credit=3.0,
                   semester="2024-2025-1", teacher_id=2, description="学习关系数据库理论与SQL"),
            Course(course_no="CS202", course_name="计算机网络", credit=3.5,
                   semester="2024-2025-2", teacher_id=2, description="学习网络协议与应用"),
        ]
        db.add_all(courses)
        db.flush()
        print(f"创建课程: {len(courses)} 个")

        # === 6. 创建选课记录 ===
        enrollments = [
            Enrollment(student_id=1, course_id=1, semester="2024-2025-1"),
            Enrollment(student_id=1, course_id=2, semester="2024-2025-1"),
            Enrollment(student_id=1, course_id=3, semester="2024-2025-1"),
            Enrollment(student_id=2, course_id=1, semester="2024-2025-1"),
            Enrollment(student_id=2, course_id=3, semester="2024-2025-1"),
            Enrollment(student_id=3, course_id=1, semester="2024-2025-1"),
            Enrollment(student_id=3, course_id=2, semester="2024-2025-1"),
        ]
        db.add_all(enrollments)
        db.flush()
        print(f"创建选课记录: {len(enrollments)} 个")

        # === 7. 创建成绩 ===
        grades_data = [
            # 王同学
            Grade(student_id=1, course_id=1, regular_score=85, midterm_score=78, final_score=92, semester="2024-2025-1"),
            Grade(student_id=1, course_id=2, regular_score=90, midterm_score=82, final_score=88, semester="2024-2025-1"),
            Grade(student_id=1, course_id=3, regular_score=78, midterm_score=75, final_score=80, semester="2024-2025-1"),
            # 赵同学
            Grade(student_id=2, course_id=1, regular_score=92, midterm_score=88, final_score=95, semester="2024-2025-1"),
            Grade(student_id=2, course_id=3, regular_score=88, midterm_score=85, final_score=90, semester="2024-2025-1"),
            # 陈同学
            Grade(student_id=3, course_id=1, regular_score=70, midterm_score=65, final_score=72, semester="2024-2025-1"),
            Grade(student_id=3, course_id=2, regular_score=55, midterm_score=50, final_score=48, semester="2024-2025-1"),
        ]
        for grade in grades_data:
            grade.calculate_scores()
        db.add_all(grades_data)
        db.flush()
        print(f"创建成绩: {len(grades_data)} 条")

        db.commit()
        print("\n初始化数据完成！")
        print("=" * 50)
        print("默认账号:")
        print("  管理员: admin / admin123")
        print("  教  师: teacher001 / teacher123")
        print("  学  生: student001 / student123")
        print("=" * 50)

    except Exception as e:
        db.rollback()
        print(f"初始化失败: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
