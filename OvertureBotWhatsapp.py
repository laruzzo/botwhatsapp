from selenium import webdriver
import time
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome(ChromeDriverManager().install())
driver.get('https://web.whatsapp.com')
time.sleep(20)

contatos = [
    'Eu Mesmo'
   
    ]

mensagem1 = 'Bom dia tudo bem? Essa é uma mensagem automática enviada pelo robô que o Cezar me criou'
mensagem2 = 'Quando quiserem eu irei enviar essa mensagem pelo whatsapp para todos os clientes. Posso enviar por exemplo toda a terça feira as 10 da manhã. Bacana né? Vejam abaixo como vai ficar a mensagem.'
mensagem3 = 'Somos a Overture Cervejaria! Como está o seu estoque de cerveja?'
mensagem4 = 'Segue a disponibilidade da semana:'
mensagem5 = '#1 Overture IPA Side of the Moon, 70 IBU, 6.7% ABV, Barril 30 L'
mensagem6 = 'Temos garrafas e growlers'



def buscar_contato(contato):
    campo_pesquisa = driver.find_element_by_xpath('//div[contains(@class,"copyable-text selectable-text")]')
    time.sleep(3)
    campo_pesquisa.click()
    campo_pesquisa.send_keys(contato)
    campo_pesquisa.send_keys(Keys.ENTER)

def enviar_mensagem(mensagem):
    time.sleep(1)
    campo_mensagem = driver.find_elements_by_xpath('//div[contains(@class,"copyable-text selectable-text")]')
    campo_mensagem[1].click()
    campo_mensagem[1].send_keys(mensagem)
    campo_mensagem[1].send_keys(Keys.ENTER)


for contato in contatos:
    buscar_contato(contato)
    enviar_mensagem(mensagem1)
    enviar_mensagem(mensagem2)
    enviar_mensagem(mensagem3)
    enviar_mensagem(mensagem4)
    enviar_mensagem(mensagem5)
    enviar_mensagem(mensagem6)


