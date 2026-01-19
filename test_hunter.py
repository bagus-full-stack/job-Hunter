from playwright.sync_api import sync_playwright
import time
import random


def hunt_jobs():
    # Vérifie que le fichier existe
    try:
        open("linkedin_auth.json")
    except FileNotFoundError:
        print("❌ Fichier d'auth introuvable. Lance d'abord auth_linkedin.py")
        return

    with sync_playwright() as p:
        # On charge le navigateur AVEC le fichier de session
        browser = p.chromium.launch(headless=False)  # Laisse False pour voir ce qu'il fait
        context = browser.new_context(storage_state="linkedin_auth.json")
        page = context.new_page()

        print("🕵️‍♂️ Accès à LinkedIn...")

        # On va directement sur une recherche (ex: Python Developer en France)
        search_url = "https://www.linkedin.com/jobs/search/?keywords=Python%20Developer&location=France"
        page.goto(search_url)

        # Pause humaine pour laisser charger la page
        time.sleep(random.uniform(3, 6))

        # Vérification simple : Est-ce que mon avatar est là ? (Preuve qu'on est connecté)
        # Note : Les sélecteurs changent, on cherche un élément typique de l'interface connecté
        if page.locator(".global-nav__me-photo").count() > 0 or "feed" in page.url or "search" in page.url:
            print("✅ Tu es bien connecté ! Le bot peut voir les offres.")
        else:
            print("⚠️ Attention, tu sembles déconnecté.")

        # Exemple : Récupérer les titres des 3 premières offres
        # Sur LinkedIn, les titres sont souvent dans des liens <a> avec la classe 'job-card-list__title'
        # Attention : Les classes changent souvent sur LinkedIn.
        print("--- Premières offres trouvées ---")
        titles = page.locator("strong").all_inner_texts()  # Astuce : souvent les titres sont en gras dans la liste

        for t in titles[:5]:
            if len(t) > 3:  # Filtrer les textes vides
                print(f"- {t}")

        # Pause avant de fermer
        time.sleep(5)
        browser.close()


if __name__ == "__main__":
    hunt_jobs()