import unittest
from unittest.mock import patch
from queue import Queue
import RequestQueueProcessor


class TestRequestQueueProcessor(unittest.TestCase):

    def setUp(self):
        """
        Скидаємо глобальний стан (чергу та лічильник) перед кожним тестом,
        щоб забезпечити ізоляцію тестів.
        """
        RequestQueueProcessor.request_queue = Queue()
        RequestQueueProcessor.request_counter = 0

    @patch('builtins.print')
    def test_generate_request(self, mock_print):
        """
        Тестує створення заявки: перевіряє збільшення лічильника,
        наявність елемента в черзі та структуру даних.
        """
        RequestQueueProcessor.generate_request()

        # Перевірка лічильника
        self.assertEqual(RequestQueueProcessor.request_counter, 1)

        # Перевірка черги
        self.assertFalse(RequestQueueProcessor.request_queue.empty())
        self.assertEqual(RequestQueueProcessor.request_queue.qsize(), 1)

        # Перевірка структури заявки
        item = RequestQueueProcessor.request_queue.get()
        self.assertEqual(item['id'], 1)
        self.assertIn(item['type'], ["Payment", "Support", "Info"])
        self.assertTrue("timestamp" in item)

        # Перевірка виводу
        mock_print.assert_called()

    @patch('RequestQueueProcessor.time.sleep')
    @patch('builtins.print')
    def test_process_request_success(self, mock_print, mock_sleep):
        """
        Тестує успішну обробку заявки (коли черга не пуста).
        """
        # Підготовка: додаємо заявку
        RequestQueueProcessor.generate_request()

        # Виконання
        RequestQueueProcessor.process_request()

        # Перевірки
        self.assertTrue(RequestQueueProcessor.request_queue.empty(), "Черга має бути пустою після обробки")
        mock_sleep.assert_called_once_with(0.5)  # Перевірка виклику sleep

        # Перевірка повідомлень про успіх
        # Перевіряємо останній виклик print
        last_print_args = mock_print.call_args[0][0]
        self.assertIn("оброблено успішно", last_print_args)

    @patch('builtins.print')
    def test_process_request_empty(self, mock_print):
        """
        Тестує спробу обробки, коли черга пуста.
        """
        # Переконуємось, що черга пуста
        self.assertTrue(RequestQueueProcessor.request_queue.empty())

        # Виконання
        RequestQueueProcessor.process_request()

        # Перевірка
        mock_print.assert_called_with("[!] Черга пуста. Немає заявок для обробки.")

    @patch('builtins.input', side_effect=['g', 'g', 'p', 'q'])
    @patch('RequestQueueProcessor.time.sleep')
    @patch('builtins.print')
    def test_main_workflow_valid_commands(self, mock_print, mock_sleep, mock_input):
        """
        Інтеграційний тест main() з валідними командами.
        Сценарій: Згенерувати -> Згенерувати -> Обробити -> Вийти.
        """
        RequestQueueProcessor.main()

        # В кінці має залишитися 1 заявка (2 створено, 1 оброблено)
        self.assertEqual(RequestQueueProcessor.request_counter, 2)
        self.assertEqual(RequestQueueProcessor.request_queue.qsize(), 1)

        # Перевіряємо, що sleep викликався 1 раз (для команди 'p')
        mock_sleep.assert_called_once()

    @patch('builtins.input', side_effect=['invalid', '123', 'q'])
    @patch('builtins.print')
    def test_main_invalid_commands(self, mock_print, mock_input):
        """
        Тестує main() з невірними командами.
        """
        RequestQueueProcessor.main()

        # Перевіряємо, чи було виведено повідомлення про помилку
        error_msg_found = any("Невідома команда" in str(call) for call in mock_print.call_args_list)
        self.assertTrue(error_msg_found, "Має бути повідомлення про невідому команду")

    @patch('builtins.input', side_effect=['G', 'P', 'Q'])
    @patch('RequestQueueProcessor.time.sleep')
    @patch('builtins.print')
    def test_main_case_insensitivity(self, mock_print, mock_sleep, mock_input):
        """
        Тестує, чи працює програма з великими літерами (G, P, Q).
        """
        RequestQueueProcessor.main()

        # Якщо команди спрацювали, лічильник має бути 1 (G), черга пуста (P), цикл завершено (Q)
        self.assertEqual(RequestQueueProcessor.request_counter, 1)
        self.assertTrue(RequestQueueProcessor.request_queue.empty())


if __name__ == '__main__':
    unittest.main()