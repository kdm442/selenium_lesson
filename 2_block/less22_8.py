from selenium import webdriver
from selenium.webdriver.common.by import  By
import time 
import os
try:
    #откроем сайт 
    link ="https://suninjuly.github.io/file_input.html"
    browser = webdriver.Chrome()
    browser.get(link)

    #заполняем имя,фамилию,почту
    input_name =browser.find_element(By.NAME,'firstname')
    input_name.send_keys('Misha')

    input_surname =browser.find_element(By.NAME,'lastname')
    input_surname.send_keys('Ilichev')

    input_email =browser.find_element(By.NAME,'email')
    input_email.send_keys('misha@gmail.com')

    #работа с файлом///////////////////
    current_dir = os.path.abspath(os.path.dirname(__file__))    # получаем путь к директории текущего исполняемого файла 
    file_path = os.path.join(current_dir, 'test.txt') 

    with open("test.txt", "w") as file:
        content = file.write("automationbypython")  #создаем  test.txt file

    click_file = browser.find_element(By.NAME,'file')
    click_file.send_keys(file_path)

    #удаляем созданный файл 
    os.remove('test.txt')

    #нажать submit
    submit = browser.find_element(By.CSS_SELECTOR,"button[type='submit']")
    submit.click()

finally:
    time.sleep(5)

    browser.quit()