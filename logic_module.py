from classes import Node, LinkedList



"""
Класс для работы с многочленами-
1)парсинг строки
2)отсортировать по степени
3)приведение подобных(буква и степень)
4)вывод в строку
5)обработка файла
"""



class Polynomial:
    def __init__(self):
        self.polynomial_elements = LinkedList()

    def from_string(self,expression:str):
        self.polynomial_elements.clear()
        clean_expression = expression.replace(" ","")
        if not clean_expression:
            raise ValueError("СТРОКА МНОГОЧЛЕНА ПУСТА!")


        current_index = 0
        string_length = len(clean_expression)
        while current_index < string_length:
            sign = 1
            if clean_expression[current_index] == "+":
                current_index += 1
            elif clean_expression[current_index] == "-":
                sign = -1
                current_index += 1

            temp_coefficient = ""
            while (current_index < string_length and clean_expression[current_index].isdigit()):
                temp_coefficient += clean_expression[current_index]
                current_index += 1

            if temp_coefficient == "":
                coefficient = sign * 1
            else:
                coefficient = sign * int(temp_coefficient)

            if(current_index < string_length and clean_expression[current_index].isalpha()):
                current_index += 1

                if(current_index < string_length and clean_expression[current_index] == "^"):
                    current_index += 1
                    temp_degree=""
                    while(current_index < string_length and clean_expression[current_index].isdigit()):
                        temp_degree += clean_expression[current_index]
                        current_index += 1
                    if not temp_degree:
                        raise ValueError("ПРОПУСТИЛИ СТЕПЕНЬ ПОСЛЕ ЗНАКА: '^'")
                    degree = int(temp_degree)
                else:
                    degree = 1
            else:
                degree = 0
            self.polynomial_elements.append(coefficient, degree)


    def simplify_and_sort(self):
        if not self.polynomial_elements.head:
            return

        sorted_head = None
        current = self.polynomial_elements.head

        while current:
            next_node = current.next
            current.next = None
            sorted_head = self.sorted_insert(sorted_head,current)
            current = next_node
        self.polynomial_elements.head = sorted_head

        current = self.polynomial_elements.head
        while current and current.next:
            if current.degree == current.next.degree:
                current.coefficient += current.next.coefficient
                current.next = current.next.next
            else:
                current = current.next


        previous_node = None
        current = self.polynomial_elements.head
        while current:
            if current.coefficient == 0 and current != self.polynomial_elements.head:
                previous_node.next = current.next
                current = current.next
            elif current.coefficient == 0 and current == self.polynomial_elements.head:
                if current.next:
                    self.polynomial_elements.head = current.next
                    current = self.polynomial_elements.head
                else:
                    break
            else:
                previous_node = current
                current = current.next

    def sorted_insert(self,head: Node , new_node: Node):
        if not head or head.degree <= new_node.degree:
            new_node.next = head
            return new_node

        current = head
        while current.next and current.next.degree > new_node.degree:
            current = current.next

        new_node.next = current.next
        current.next = new_node
        return head

    def to_string(self,variable_character: str="x"):
        if not self.polynomial_elements.head:
            return "0"

        string_segments = []
        current = self.polynomial_elements.head
        while current:
            if current.coefficient == 0:
                current = current.next
                continue

            sign_string = ""
            if current.coefficient > 0 and string_segments:
                sign_string = " + "
            elif current.coefficient < 0:
                sign_string = " - " if string_segments else"-"

            absolute_coefficient = abs(current.coefficient)
            coefficient_string = ""
            if absolute_coefficient != 1 or current.degree == 0:
                coefficient_string = str(absolute_coefficient)

            if current.degree == 0:
                element_string = f"{sign_string}{coefficient_string}"
            elif current.degree == 1:
                element_string = f"{sign_string}{coefficient_string}{variable_character}"
            else:
                element_string = f"{sign_string}{coefficient_string}{variable_character}^{current.degree}"

            string_segments.append(element_string)
            current = current.next
        return "".join(string_segments) if string_segments else "0"


    def process_file(self,filename:str):
        with open(filename,"r",encoding="utf-8") as file:
            lines = file.readlines()
            if not lines:
                raise ValueError("ФАЙЛ ПУСТ,НЕ СОДЕРЖИТ ВЫРАЖЕНИЕ!")
            raw_expression = lines[0].strip()
            if raw_expression == "":
                raise ValueError("ФАЙЛ СОДЕРЖИТ ПУСТУЮ СТРОКУ!")


        variable_character = "x"
        for character in raw_expression:
            if character.isalpha():
                variable_character = character
                break

        self.from_string(raw_expression)
        self.simplify_and_sort()
        result_string = self.to_string(variable_character)

        with open(filename,"a",encoding="utf-8") as file:
            file.write(f"\n{result_string}")






