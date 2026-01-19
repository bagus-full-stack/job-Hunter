from playwright.sync_api import sync_playwright
import time


def login_and_save_cookies():
    with sync_playwright() as p:
        # On lance le navigateur en mode VISIBLE (headless=False)
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("1. Ouverture de la page de connexion...")
        page.goto("https://www.linkedin.com/login")

        print("🚨 ACTION REQUISE : Connecte-toi manuellement dans la fenêtre qui s'est ouverte.")
        print("Saisis ton email, ton mot de passe et valide la 2FA si nécessaire.")
        print("Le script attend que tu sois redirigé vers le fil d'actualité (URL contient '/feed').")

        # Le script attend que l'URL change pour indiquer le succès
        try:
            page.wait_for_url("**/feed/**", timeout=120000)  # 2 minutes max pour se co
            print("✅ Connexion détectée !")
        except:
            print("❌ Temps écoulé ou erreur de connexion.")
            browser.close()
            return

        # Sauvegarde des cookies et du localStorage
        context.storage_state(path="linkedin_auth.json")
        print("💾 Session sauvegardée dans 'linkedin_auth.json'.")

        # On laisse ouvert 2 secondes pour être sûr
        time.sleep(2)
        browser.close()


if __name__ == "__main__":
    login_and_save_cookies()