import tkinter as tk
from tkinter import ttk
import random
import time

# --- Thuật toán sắp xếp ---
def bubble_sort(data, draw_data, speed):
    n = len(data)
    for i in range(n-1):
        for j in range(n-i-1):
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]
                draw_data(data, ['red' if x == j or x == j+1 else 'blue' for x in range(len(data))])
                time.sleep(speed)
    draw_data(data, ['green' for _ in range(len(data))])


def partition(data, head, tail, draw_data, speed):
    border = head
    pivot = data[tail]
    draw_data(data, get_colors(len(data), head, tail, border, border))
    time.sleep(speed)

    for j in range(head, tail):
        if data[j] < pivot:
            draw_data(data, get_colors(len(data), head, tail, border, j, True))
            time.sleep(speed)
            data[border], data[j] = data[j], data[border]
            border += 1
        draw_data(data, get_colors(len(data), head, tail, border, j))
        time.sleep(speed)
    # Swap pivot
    draw_data(data, get_colors(len(data), head, tail, border, tail, True))
    time.sleep(speed)
    data[border], data[tail] = data[tail], data[border]
    return border


def quick_sort(data, head, tail, draw_data, speed):
    if head < tail:
        partition_idx = partition(data, head, tail, draw_data, speed)
        quick_sort(data, head, partition_idx-1, draw_data, speed)
        quick_sort(data, partition_idx+1, tail, draw_data, speed)
    draw_data(data, ['green' for _ in range(len(data))])


def get_colors(length, head, tail, border, curr_idx, swapping=False):
    colors = []
    for i in range(length):
        if i >= head and i <= tail:
            colors.append('gray')
        else:
            colors.append('white')

        if i == tail:
            colors[i] = 'red'
        elif i == border:
            colors[i] = 'blue'
        elif i == curr_idx:
            colors[i] = 'yellow'

        if swapping:
            if i == border or i == curr_idx:
                colors[i] = 'green'
    return colors


def merge_sort(data, draw_data, speed):
    merge_sort_alg(data, 0, len(data)-1, draw_data, speed)
    draw_data(data, ['green' for _ in range(len(data))])


def merge_sort_alg(data, left, right, draw_data, speed):
    if left < right:
        middle = (left + right) // 2
        merge_sort_alg(data, left, middle, draw_data, speed)
        merge_sort_alg(data, middle+1, right, draw_data, speed)
        merge(data, left, middle, right, draw_data, speed)


def merge(data, left, middle, right, draw_data, speed):
    left_part = data[left:middle+1]
    right_part = data[middle+1:right+1]

    left_idx = 0
    right_idx = 0
    for data_idx in range(left, right+1):
        if left_idx < len(left_part) and right_idx < len(right_part):
            if left_part[left_idx] <= right_part[right_idx]:
                data[data_idx] = left_part[left_idx]
                left_idx += 1
            else:
                data[data_idx] = right_part[right_idx]
                right_idx += 1
        elif left_idx < len(left_part):
            data[data_idx] = left_part[left_idx]
            left_idx += 1
        else:
            data[data_idx] = right_part[right_idx]
            right_idx += 1
        draw_data(data, ['purple' if x >= left and x <= right else 'white' for x in range(len(data))])
        time.sleep(speed)

# --- GUI ---
def draw_data(data, colorArray):
    canvas.delete("all")
    c_height = 380
    c_width = 800
    x_width = c_width / (len(data) + 1)
    offset = 30
    spacing = 10
    normalized_data = [i / max(data) for i in data]

    for i, height in enumerate(normalized_data):
        x0 = i * x_width + offset + spacing
        y0 = c_height - height * 340
        x1 = (i + 1) * x_width + offset
        y1 = c_height
        canvas.create_rectangle(x0, y0, x1, y1, fill=colorArray[i])
        canvas.create_text(x0 + 2, y0, anchor=tk.SW, text=str(data[i]), fill="white", font=("Arial", 7))

    window.update_idletasks()


def generate_data():
    global data
    data = [random.randint(10, 100) for _ in range(size_scale.get())]
    draw_data(data, ['blue' for _ in range(len(data))])


def start_algorithm():
    global data
    if algo_menu.get() == 'Bubble Sort':
        bubble_sort(data, draw_data, speed_scale.get())
    elif algo_menu.get() == 'Quick Sort':
        quick_sort(data, 0, len(data)-1, draw_data, speed_scale.get())
    elif algo_menu.get() == 'Merge Sort':
        merge_sort(data, draw_data, speed_scale.get())


# --- Tạo cửa sổ ---
window = tk.Tk()
window.title("Sorting Visualizer")
window.maxsize(900, 600)
window.config(bg="black")

algo_name = tk.StringVar()
algo_menu = ttk.Combobox(window, textvariable=algo_name, values=['Bubble Sort', 'Quick Sort', 'Merge Sort'])
algo_menu.current(0)

speed_scale = tk.DoubleVar()
size_scale = tk.IntVar()

ui_frame = tk.Frame(window, width=900, height=200, bg="grey")
ui_frame.grid(row=0, column=0, padx=10, pady=5)

canvas = tk.Canvas(window, width=870, height=380, bg="black")
canvas.grid(row=1, column=0, padx=10, pady=5)

# --- Giao diện người dùng ---
tk.Label(ui_frame, text="Algorithm:", bg="grey").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
algo_menu.grid(row=0, column=1, padx=5, pady=5)

tk.Label(ui_frame, text="Speed (sec):", bg="grey").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
tk.Scale(ui_frame, from_=0.001, to=0.3, length=200, digits=3, resolution=0.001, orient=tk.HORIZONTAL, variable=speed_scale).grid(row=1, column=1, padx=5, pady=5)

tk.Label(ui_frame, text="Array Size:", bg="grey").grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
tk.Scale(ui_frame, from_=10, to=100, length=200, orient=tk.HORIZONTAL, variable=size_scale).grid(row=2, column=1, padx=5, pady=5)

tk.Button(ui_frame, text="Generate", command=generate_data, bg="green", fg="white").grid(row=3, column=0, padx=5, pady=5)
tk.Button(ui_frame, text="Start", command=start_algorithm, bg="blue", fg="white").grid(row=3, column=1, padx=5, pady=5)

data = []
window.mainloop()
