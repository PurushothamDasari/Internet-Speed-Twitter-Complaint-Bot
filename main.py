from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.keys import Keys
import os, random
from time import sleep
from dotenv import load_dotenv
load_dotenv()

# exceptions
from selenium.common.exceptions import TimeoutException, NoSuchElementException

PROMISED_DOWN= 150
PROMISED_UP= 10
USER_NAME=os.environ.get("USER_NAME")
TWITTER_PASSWORD=os.environ.get("TWITTER_PASSWORD")
TWITTER_EMAIL=os.environ.get("TWITTER_EMAIL")
SPEED_TEST_URL="https://www.speedtest.net/"
TWITTER_URL="https://x.com/i/flow/login"
class InternetSpeedTwitterBot:
    def __init__(self):
        self.chrome_options = webdriver.ChromeOptions()
        # Keep the browser open if the script finishes or crashes.
        # If True, you need to *manually* QUIT Chrome before you re-run the script.
        self.chrome_options.add_experimental_option("detach", True)
        # Create a folder for the Chrome Profile Selenium will use every time
        self.user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
        # include double -- for command line argument to Chrome
        self.chrome_options.add_argument(f"--user-data-dir={self.user_data_dir}")
        self.driver = webdriver.Chrome(self.chrome_options)
        self.wait = WebDriverWait(self.driver, 5)
        self.down=0
        self.up=0
    def get_internet_speed(self):
        self.driver.get(SPEED_TEST_URL)

        try:
            policy_accept_popup_button=self.wait.until(ec.presence_of_element_located((By.ID, "onetrust-accept-btn-handler")))
            policy_accept_popup_button.click()
        except TimeoutException:
            print("No pop message showed up")
        else:
            print("cleared the pop up message")
        finally:
            go_button=self.wait.until(ec.presence_of_element_located((By.CLASS_NAME, "start-text")))
            # go_button=self.driver.find_element(By.CLASS_NAME, value="start-text")
            go_button.click()
            sleep(60)
            try:
                self.up=float((self.wait.until(ec.presence_of_element_located((By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span')))).text)
                self.down=float((self.wait.until(ec.presence_of_element_located((By.XPATH, '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span')))).text)
            except TimeoutException:
                self.driver.refresh()
                go_button = self.wait.until(ec.presence_of_element_located((By.CLASS_NAME, "start-text")))
                # go_button=self.driver.find_element(By.CLASS_NAME, value="start-text")
                go_button.click()
                sleep(60)
                self.up = float((self.wait.until(ec.presence_of_element_located((By.XPATH,
                                                                                 '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span')))).text)
                self.down = float((self.wait.until(ec.presence_of_element_located((By.XPATH,
                                                                                   '//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span')))).text)
            else:
                print(f"up: {self.up}")
                print(f"down: {self.down}")
    def tweet_at_provider(self,tweet):
        self.driver.get(TWITTER_URL)
        sleep(2)
        #enterting username.
        username_entry = self.wait.until(ec.presence_of_element_located((By.NAME, "text")))
        for letter in USER_NAME:
            sleep(random.uniform(0.05,0.5))
            username_entry.send_keys(letter)
        username_entry.send_keys(Keys.ENTER)
        sleep(2)
        try:
            verification_entry=self.driver.find_element(By.NAME, "text")
        except NoSuchElementException:
            print("No security verification needed")
        else:
            print("security verification needed")
            print("entering email...")
            for letter in TWITTER_EMAIL:
                sleep(random.uniform(0.05,0.5))
                verification_entry.send_keys(letter)
            verification_entry.send_keys(Keys.ENTER)
        finally:
            #entering password.
            sleep(2)
            print("entering password...")
            password_entry = self.wait.until(ec.presence_of_element_located((By.NAME, "password")))
            for letter in TWITTER_PASSWORD:
                sleep(random.uniform(0.05,0.5))
                password_entry.send_keys(letter)
            sleep(2)
            password_entry.send_keys(Keys.ENTER)
            sleep(5)
            #typing in the tweet.
            print("opened twitter and started tweeting")
            tweet_entry=self.wait.until(ec.presence_of_element_located((By.XPATH, '//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/div[1]/div/div/div/div/div/div/div/div/div/div/div/div[1]/div/div/div/div/div/div[2]/div/div/div/div')))
            for letter in tweet:
                sleep(random.uniform(0.05,0.1))
                tweet_entry.send_keys(letter)
            sleep(2)
            #posting the tweet.
            print("posting now...")
            post_button= self.wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[3]/div/div[2]/div[1]/div/div/div/div[2]/div[2]/div[2]/div/div/div/button/div/span/span')))
            post_button.click()

bot = InternetSpeedTwitterBot()
bot.get_internet_speed()
if bot.up<PROMISED_UP or bot.down<PROMISED_DOWN:
    send_tweet=f" Goodbye i am not paying for your filthy little internet.\nLook at the speeds you promised and what i am getting\n[Download: {bot.down}Mbps/{PROMISED_DOWN}Mbps & Upload: {bot.up}Mbps/{PROMISED_UP}Mbps]"
    bot.tweet_at_provider(send_tweet)