class Pagination:
    def __init__(self, data, page_size):
        self.data = data
        self.page_size = page_size
        self.current_page = 1

    def get_page(self, page_number):
        start_index = (page_number - 1) * self.page_size
        end_index = start_index + self.page_size
        return self.data[start_index:end_index]

    def get_page_count(self):
        return -(-len(self.data) // self.page_size)

    def next_page(self):
        if self.current_page < self.get_page_count():
            self.current_page += 1
            return self.get_page(self.current_page)
        else:
            return None

    def previous_page(self):
        if self.current_page > 1:
            self.current_page -= 1
            return self.get_page(self.current_page)
        else:
            return None

    def get_current_page(self):
        return self.get_page(self.current_page)

data = [i for i in range(100)]
pagination = Pagination(data, 10)
print(pagination.get_page(1))
print(pagination.get_page_count())
print(pagination.next_page())
print(pagination.previous_page())
print(pagination.get_current_page())