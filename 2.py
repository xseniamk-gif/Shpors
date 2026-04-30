import csv
import json


def process_departments(input_file="departments.csv", output_file="report.json"):
    # Словарь для хранения данных по отделам
    departments = {}

    # Читаем CSV файл
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter=';')

        for row in reader:
            department = row['department']
            specialization = row['specialization']
            experience = int(row['experience'])
            budget = int(row['budget'])

            # Если отдела ещё нет в словаре, создаём
            if department not in departments:
                departments[department] = {
                    'specialization': specialization,
                    'experience': experience,
                    'budget': budget
                }
            else:
                # Обновляем максимальную специализацию (лексикографически)
                if specialization > departments[department]['specialization']:
                    departments[department]['specialization'] = specialization

                # Обновляем максимальный опыт
                if experience > departments[department]['experience']:
                    departments[department]['experience'] = experience

                # Добавляем к бюджету
                departments[department]['budget'] += budget

    # Записываем результат в JSON
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(departments, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    process_departments()