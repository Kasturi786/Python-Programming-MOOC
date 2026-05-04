# WRITE YOUR SOLUTION HERE:
class ListHelper:

    @classmethod
    def greatest_frequency(cls, my_list: list):
        my_dict = {}
        greatest_frequency = 0
        greatest_frequency_item = None
        for item in my_list:
            if item not in my_dict.keys():
                my_dict[item] = 1
            else:
                my_dict[item] += 1
        for key in my_dict.keys():
            if my_dict[key] > greatest_frequency:
                greatest_frequency_item = key
                greatest_frequency = my_dict[key]

        return greatest_frequency_item

    @classmethod
    def doubles(cls, my_list: list):
        my_dict = {}
        count = 0
        for item in my_list:
            if item not in my_dict.keys():
                my_dict[item] = 1
            else:
                my_dict[item] += 1
        for key in my_dict.keys():
            if my_dict[key] >=2:
                count += 1

        return count
