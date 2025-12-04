#!/data/data/com.termux/files/usr/bin/python3
"""
BOT PARA TERMUX COM ROTAÇÃO DE PROXIES
Funciona mas é LENTO
"""

import os
import sys
import time
import random
import requests
import threading
from datetime import datetime

# Configurações
class TermuxBotConfig:
    TARGET_URL = "https://noticias-tech.netlify.app"
    MAX_SESSIONS = 50  # Por segurança
    DELAY_BETWEEN = (300, 900)  # 5-15 minutos
    USE_TOR = False  # Muito lento no Android

class TermuxProxyBot:
    def __init__(self):
        print("📱 Termux Proxy Bot Inicializado")
        print("⚠️  AVISO: Celular pode superaquecer!")
        
        self.session_count = 0
        self.proxy_list = self.load_proxies()
        
    def load_proxies(self):
        """Carrega proxies públicas"""
        sources = [
            "https://api.proxyscrape.com/v2/?request=getproxies&protocol=http",
            "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt"
        ]
        
        proxies = []
        for url in sources:
            try:
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    lines = response.text.strip().split('\n')
                    for line in lines:
                        if ':' in line:
                            proxies.append(f"http://{line.strip()}")
            except:
                continue
        
        print(f"📡 {len(proxies)} proxies carregadas")
        return proxies
    
    def rotate_ip_natively(self):
        """Tenta rodar IP nativo do celular (3G/4G/5G)"""
        # No Android você pode:
        # 1. Alternar entre WiFi e Dados
        # 2. Usar modo avião
        # 3. Mudar APN
        
        methods = [
            self.toggle_airplane_mode,
            self.switch_wifi_data,
            self.change_apn_settings
        ]
        
        try:
            method = random.choice(methods)
            return method()
        except:
            return False
    
    def toggle_airplane_mode(self):
        """Alterna modo avião via Termux API"""
        try:
            # Precisa do Termux:API instalado
            os.system("termux-toast 'Alternando modo avião...'")
            os.system("termux-telephony-call airplane")
            time.sleep(5)
            os.system("termux-telephony-call airplane")
            time.sleep(10)  # Aguarda reconexão
            return True
        except:
            return False
    
    def switch_wifi_data(self):
        """Alterna entre WiFi e dados móveis"""
        try:
            # Desabilita WiFi
            os.system("termux-wifi-enable false")
            time.sleep(3)
            
            # Habilita dados
            os.system("termux-wifi-enable true")
            time.sleep(5)
            
            return True
        except:
            return False
    
    def run_bot_session(self):
        """Executa uma sessão"""
        try:
            # Escolhe proxy aleatória
            proxy = random.choice(self.proxy_list) if self.proxy_list else None
            proxies = {'http': proxy, 'https': proxy} if proxy else None
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Linux; Android 10; SM-G973F) AppleWebKit/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7',
            }
            
            # Faz a requisição
            response = requests.get(
                TermuxBotConfig.TARGET_URL,
                headers=headers,
                proxies=proxies,
                timeout=30
            )
            
            self.session_count += 1
            
            status = "✅" if response.status_code == 200 else "⚠️"
            print(f"{status} Sessão {self.session_count} | Status: {response.status_code}")
            
            # Simula tempo na página
            time.sleep(random.randint(30, 90))
            
            return True
            
        except Exception as e:
            print(f"❌ Erro: {e}")
            return False
    
    def start(self):
        """Inicia o bot"""
        print("🚀 Iniciando bot no Termux...")
        print("📱 Dispositivo: Android + Termux")
        print("🎯 Alvo: https://noticias-tech.netlify.app")
        print("⚠️  Mantenha carregador conectado!")
        
        while self.session_count < TermuxBotConfig.MAX_SESSIONS:
            success = self.run_bot_session()
            
            if success:
                # Rotaciona IP ocasionalmente
                if random.random() > 0.7:
                    print("🔄 Tentando rotacionar IP...")
                    self.rotate_ip_natively()
            
            # Delay entre sessões
            delay = random.randint(*TermuxBotConfig.DELAY_BETWEEN)
            print(f"⏸️ Próxima sessão em {delay//60} minutos")
            time.sleep(delay)
        
        print(f"🎯 {self.session_count} sessões completadas")

# Execução
if __name__ == "__main__":
    bot = TermuxProxyBot()
    bot.start()