// priority: 0

/**
 * Titres dessines du livre de quetes, dans la langue du joueur.
 *
 * FTB Quests ne traduit pas les images d'un chapitre. Le livre ne cite donc que les images anglaises
 * (textures/quests/chapitres/titre_*.png et section_*.png). Quand le jeu est en francais (fr_fr), ce script
 * affiche a leur place la version de textures/quests/chapitres/fr_fr/. Il ne touche qu'a l'affichage, jamais
 * aux fichiers du livre ; en mode edition, il remet l'anglais pour que rien d'autre ne soit enregistre.
 * En cas d'erreur, les titres restent en anglais.
 */
const $EcQuestFile = Java.loadClass('dev.ftb.mods.ftbquests.client.ClientQuestFile')
const $EcImageIcon = Java.loadClass('dev.ftb.mods.ftblibrary.icon.ImageIcon')
const $EcRL = Java.loadClass('net.minecraft.resources.ResourceLocation')

const EC_BASE = 'eternalcraft:textures/quests/chapitres/'
const EC_FR = EC_BASE + 'fr_fr/'

let ecLivre = null
let ecLangue = ''
let ecPanne = false
let ecTic = 0

function ecImagesDuLivre(livre, francais) {
  let n = 0
  livre.forAllChapters(chapitre => {
    chapitre.getImages().forEach(image => {
      let nom = String(image.getImage().toString())
      if (nom.indexOf(EC_BASE) != 0) return
      let fichier = nom.substring(nom.lastIndexOf('/') + 1)
      if (fichier.indexOf('titre_') != 0 && fichier.indexOf('section_') != 0) return
      let voulu = (francais ? EC_FR : EC_BASE) + fichier
      if (nom != voulu) {
        image.setImage(new $EcImageIcon(new $EcRL(voulu))) // pas Icon.getIcon : ses surcharges sont ambigues pour Rhino
        n++
      }
    })
  })
  return n
}

ClientEvents.tick(event => {
  if (ecPanne || ++ecTic % 10 != 0) return
  try {
    let livre = $EcQuestFile.INSTANCE
    if (livre == null) {
      ecLivre = null
      return
    }
    let francais = String(Client.getLanguageManager().getSelected()) == 'fr_fr' && !livre.canEdit()
    let langue = francais ? 'fr_fr' : 'en_us'
    if (livre === ecLivre && langue == ecLangue) return
    if (livre.getAllChapters().isEmpty()) return // livre pas encore recu du serveur
    let n = ecImagesDuLivre(livre, francais)
    ecLivre = livre
    ecLangue = langue
    if (n > 0) console.info('Livre de quetes : ' + n + ' titres en ' + langue)
  } catch (e) {
    ecPanne = true
    console.error('Livre de quetes : titres laisses en anglais (' + e + ')')
  }
})
