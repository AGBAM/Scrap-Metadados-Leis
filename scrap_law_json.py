from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

options = webdriver.ChromeOptions()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver=webdriver.Chrome(options=options)
url='https://itaborai.cespro.com.br/visualizarLegislacao.php?cdMunicipio=6759'
driver.get(url)



def raspar(url2,leis,assuntos,status,links,p):
    driver.get(url2+f'&nPage={p}')
    elemento = WebDriverWait(driver, 500).until(
    EC.element_to_be_clickable((By.XPATH,'//*[@id="app_cespro"]/div[2]/section/div/div[1]/div/h4/font')))
    temp=driver.find_element(By.XPATH,'//*[@id="app_cespro"]/div[2]/section/div/div[4]/div')
    t=temp.find_elements(By.CLASS_NAME,'ads_card_content.media-body')
    for i in t:
        textos=i.text.split('\n')
        leis.append(textos[0])
        assuntos.append(textos[1])
        status.append(textos[2])
        link=i.find_element(By.TAG_NAME,'a').get_attribute("href")
        links.append(link)
    return leis,assuntos,status,links

def principal(palavras_chave,path_save):
    for chave in palavras_chave:
        caixa=WebDriverWait(driver, 500).until(
            EC.element_to_be_clickable((By.XPATH,'//*[@id="app_cespro"]/header/div[2]/div/div[2]/form/div/div/div[1]/input')))
        time.sleep(1)
        caixa.clear()
        caixa.send_keys(chave)
        driver.find_element(By.XPATH,'//*[@id="app_cespro"]/header/div[2]/div/div[2]/form/div/div/div[2]/button[1]').click()
        elemento = WebDriverWait(driver, 500).until(
            EC.element_to_be_clickable((By.XPATH,'//*[@id="app_cespro"]/div[2]/section/div/div[1]/div/h4/font')))

        temp=driver.find_element(By.XPATH,'//*[@id="app_cespro"]/div[2]/section/div/div[4]/div')
        t=temp.find_elements(By.CLASS_NAME,'ads_card_content.media-body')

        url2=driver.current_url
        leis=[]
        assuntos=[]
        status=[]
        links=[]

        for p in range(1,int(elemento.text)+1):
            j=raspar(url2=url2,leis=leis,assuntos=assuntos,status=status,links=links,p=p)
            leis=j[0]
            assuntos=j[1]
            status=j[2]
            links=j[3]


        driver.get(url)
        pd.DataFrame({'leis':leis,'assuntos':assuntos,'status':status,'links':links}).to_json(f'{path_save}'+"\\"+f'{chave}.json')

    driver.quit()
principal(['iptu','divida ativa'],r"C:\Users\antho\OneDrive\Desktop\pasta_teste")
    






    
