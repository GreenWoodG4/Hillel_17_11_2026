import time

def get_data():
    def get_processor_data():
        ...

    def get_memory_data():
        ...

    def get_disk_data():
        ...

    data = {}
    data = get_processor_data()
    data = get_memory_data()
    data + get_disk_data()

    return data

def proccesor_data(data):
    ...
def print_data(data):
    print(data)


def main():
    while Ture:
        data = get_data()
        new_data = process_data(data)
        print_data(new_data)

        time.sleep(3)

if __name__ == '__main__':
    main()