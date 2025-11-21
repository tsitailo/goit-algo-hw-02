from queue import Queue
import random
import time

# Створити чергу заявок
request_queue = Queue()
request_counter = 0  # Для генерації унікальних ID заявок

def generate_request():
    """
    Генерує нову заявку та додає її до черги.
    """
    global request_counter
    request_counter += 1
    # Створити нову заявку (використовуємо словник для прикладу даних)
    request_id = request_counter
    new_request = {
        "id": request_id,
        "type": random.choice(["Payment", "Support", "Info"]),
        "timestamp": time.strftime("%H:%M:%S")
    }
    
    # Додати заявку до черги
    request_queue.put(new_request)
    print(f"[+] Заявку #{request_id} додано до черги ({new_request['type']}).")

def process_request():
    """
    Обробляє заявку, видаляючи її з черги.
    """
    # Якщо черга не пуста
    if not request_queue.empty():
        # Видалити заявку з черги
        request = request_queue.get()
        
        # Обробити заявку (імітація часу обробки)
        print(f"[*] Обробка заявки #{request['id']}...")
        time.sleep(0.5) # Імітуємо час, необхідний для роботи
        print(f"[-] Заявку #{request['id']} оброблено успішно.")
    else:
        # Вивести повідомлення, що черга пуста
        print("[!] Черга пуста. Немає заявок для обробки.")

def main():
    print("Система обробки заявок запущена.")
    print("Натисніть 'g' для генерації, 'p' для обробки, 'q' для виходу.")
    
    # Головний цикл програми
    while True:
        user_input = input("\nВведіть команду (g/p/q): ").strip().lower()

        if user_input == 'g':
            # Виконати generate_request()
            generate_request()
        
        elif user_input == 'p':
            # Виконати process_request()
            process_request()
        
        elif user_input == 'q':
            print("Вихід з програми...")
            break
        
        else:
            print("Невідома команда. Спробуйте ще раз.")

if __name__ == "__main__":
    main()
