import daily_helper as dh
import shopping_list as sl
import geometry
import turtle_draw as td
import social_table as st

def task1():
    dh.add_task("remove trash")
    dh.add_task("add trash")
    dh.add_task("eat trash")
    dh.show_tasks()
    dh.remove_task(2)
    dh.show_tasks()

def task2():
    sl.add_item("apple", 5)
    sl.add_item("banana", 3)
    sl.add_item("orange", 2)
    sl.show_list()
    sl.remove_item("apple")
    sl.show_list()
    
def task3():
    geometry.geometry()

def task4():
    td.draw_figure()
    
def task5():
    st.app()
    
task5()


    