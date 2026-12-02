# -*- coding: utf-8 -*-
"""Assemble kotlin_xml.html : même parcours que jetpack.html, en vues XML."""
import re

def fig(caption, code, extra=""):
    return (
        f'<figure class="code"><figcaption><span>{caption}</span>'
        f'<button type="button" class="copy" aria-label="Copier le code">Copier</button></figcaption>'
        f'<pre><code>{code}</code></pre></figure>{extra}'
    )

def cases(rows):
    body = "".join(f"<tr><td><code>{a}</code></td><td>{b}</td></tr>" for a, b in rows)
    return (
        '<table class="cases"><thead><tr><th scope="col">Cas</th>'
        f'<th scope="col">Signification</th></tr></thead><tbody>{body}</tbody></table>'
    )

def concept(n, title, idea, syntax, rows, example, ex_cap="Exemple"):
    return f'''<div class="concept">
  <h4><span class="cn">{n}</span>{title}</h4>
  <p class="idea">{idea}</p>
  <p class="sublabel">Structure générale</p>
  {fig("Syntaxe", syntax)}
  {cases(rows)}
  <div class="work">{fig(ex_cap, example)}</div>
</div>'''

def step(tp, n, title, intro, todos, hints=None, check=None, fourni=None):
    lis = "".join(
        f'<li><span class="sl">{chr(96+i)})</span><span>{t}</span></li>'
        for i, t in enumerate(todos, 1)
    )
    hints_html = ""
    if hints:
        hi = "".join(f"<li>{h}</li>" for h in hints)
        hints_html = f'<div class="hints"><p class="boxlabel">Indices</p><ul>{hi}</ul></div>'
    check_html = f'<div class="check"><p class="boxlabel">Vérifiez</p><p>{check}</p></div>' if check else ""
    fourni_html = f'<p class="fourni">Code fourni</p><div class="work">{fourni}</div>' if fourni else ""
    return f'''<article class="ex step" id="tp{tp}-e{n}">
  <div class="exhead"><span class="exnum" aria-hidden="true">{n:02d}</span><div class="extitle"><h3>{title}</h3></div></div>
  <div class="enonce consigne"><p class="intro">{intro}</p><p class="boxlabel todolabel">À faire</p><ol class="steps todo">{lis}</ol>{hints_html}</div>
  {fourni_html}{check_html}
</article>'''

def chips(kind, items):
    lis = "".join(f"<li>{x}</li>" for x in items)
    return f'<ul class="chips {kind}">{lis}</ul>'

# ---------- TP ----------

def tp1():
    android = "".join([
        concept(1, "Structure d'un projet Views (XML)",
            "L'interface est décrite dans des fichiers <b>XML</b> du dossier <code>res/layout/</code>. Le Kotlin de l'activité affiche ce fichier et réagit aux actions. Dans Android Studio, choisissez la vue <b>Android</b> en haut du panneau de gauche.",
            """app/
├── manifests/AndroidManifest.xml
├── kotlin+java/…/MainActivity.kt
└── res/
    ├── layout/activity_main.xml   ← l'écran
    ├── drawable/                  ← images
    └── values/strings.xml         ← textes""",
            [("AndroidManifest.xml", "déclare l'appli et l'activité de départ"),
             ("MainActivity.kt", "affiche le layout avec setContentView"),
             ("res/layout/activity_main.xml", "boutons, textes, images"),
             ("res/values/strings.xml", "textes ; R.string.nom les désigne"),
             ("R.layout / R.id / R.string", "noms générés à partir des fichiers res")],
            """<span class="c">// afficher le layout</span>
setContentView(R.layout.activity_main)
<span class="c">// lire un texte de strings.xml</span>
getString(R.string.app_name)"""),
        concept(2, "Activité, setContentView et findViewById",
            "Une <b>activité</b> est un écran. Au démarrage, Android appelle <code>onCreate</code>. <code>setContentView</code> charge le XML. <code>findViewById</code> retrouve un élément grâce à son <code>android:id</code>.",
            """<span class="k">class</span> <span class="y">MainActivity</span> : <span class="y">AppCompatActivity</span>() {
    <span class="k">override fun</span> onCreate(savedInstanceState: <span class="y">Bundle</span>?) {
        <span class="k">super</span>.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        <span class="k">val</span> nom = findViewById&lt;<span class="y">TextView</span>&gt;(R.id.tvNom)
        nom.text = <span class="s">"Salma"</span>
    }
}""",
            [("AppCompatActivity", "activité classique, compatible avec les vues XML"),
             ("setContentView(R.layout.…)", "affiche le fichier XML"),
             ("@+id/tvNom", "crée l'identifiant tvNom"),
             ("R.id.tvNom", "le même identifiant, côté Kotlin"),
             ("vue.text = …", "change le texte affiché")],
            """<span class="y">&lt;TextView</span>
    <span class="y">android:id</span>=<span class="s">"@+id/tvNom"</span>
    <span class="y">android:layout_width</span>=<span class="s">"wrap_content"</span>
    <span class="y">android:layout_height</span>=<span class="s">"wrap_content"</span>
    <span class="y">android:text</span>=<span class="s">"Salma"</span> <span class="y">/&gt;</span>""",
            "Exemple · activity_main.xml"),
        concept(3, "LinearLayout : colonne et ligne",
            "<code>LinearLayout</code> empile ses enfants. <code>android:orientation=\"vertical\"</code> les place les uns sous les autres (comme une Column) ; <code>horizontal</code> les place côte à côte (comme une Row). <code>android:gravity</code> aligne le contenu à l'intérieur.",
            """<span class="y">&lt;LinearLayout</span>
    <span class="y">android:orientation</span>=<span class="s">"vertical"</span>
    <span class="y">android:gravity</span>=<span class="s">"center"</span>
    <span class="y">android:layout_width</span>=<span class="s">"match_parent"</span>
    <span class="y">android:layout_height</span>=<span class="s">"match_parent"</span><span class="y">&gt;</span>
    <span class="c">&lt;!-- enfants --&gt;</span>
<span class="y">&lt;/LinearLayout&gt;</span>""",
            [("vertical", "enfants de haut en bas"),
             ("horizontal", "enfants de gauche à droite"),
             ("gravity=center", "contenu centré dans les deux sens"),
             ("layout_gravity", "aligne un enfant dans le parent"),
             ("Space ou margin", "espace entre les enfants")],
            """<span class="y">&lt;LinearLayout</span> <span class="y">android:orientation</span>=<span class="s">"horizontal"</span> <span class="y">…</span><span class="y">&gt;</span>
    <span class="y">&lt;TextView</span> <span class="y">android:text</span>=<span class="s">"E-mail :"</span> <span class="y">android:textStyle</span>=<span class="s">"bold"</span> <span class="y">/&gt;</span>
    <span class="y">&lt;TextView</span> <span class="y">android:text</span>=<span class="s">"salma@exemple.ma"</span> <span class="y">/&gt;</span>
<span class="y">&lt;/LinearLayout&gt;</span>"""),
        concept(4, "Taille, marges et espacement",
            "Chaque vue déclare sa largeur et sa hauteur. <code>match_parent</code> prend toute la place du parent, <code>wrap_content</code> se cale sur le contenu. Les marges s'écrivent en <code>dp</code> ; la taille du texte en <code>sp</code>.",
            """android:layout_width="match_parent|wrap_content|120dp"
android:layout_height="wrap_content"
android:padding="24dp"
android:layout_marginTop="16dp"
android:textSize="32sp" """,
            [("match_parent", "toute la place du parent"),
             ("wrap_content", "juste la taille du contenu"),
             ("padding", "marge intérieure"),
             ("layout_margin", "marge extérieure"),
             ("dp / sp", "distances en dp, texte en sp")],
            """<span class="y">&lt;TextView</span>
    <span class="y">android:layout_width</span>=<span class="s">"wrap_content"</span>
    <span class="y">android:layout_height</span>=<span class="s">"wrap_content"</span>
    <span class="y">android:layout_marginTop</span>=<span class="s">"16dp"</span>
    <span class="y">android:textSize</span>=<span class="s">"32sp"</span>
    <span class="y">android:textStyle</span>=<span class="s">"bold"</span> <span class="y">/&gt;</span>"""),
        concept(5, "TextView, ImageView et ressources",
            "<code>TextView</code> affiche un texte, <code>ImageView</code> une image de <code>res/drawable</code>. Les textes fixes se rangent dans <code>strings.xml</code> : on peut traduire l'appli sans toucher au Kotlin. <code>%1$d</code> et <code>%1$s</code> sont des emplacements remplis par <code>getString</code>.",
            """<span class="y">&lt;ImageView</span>
    <span class="y">android:src</span>=<span class="s">"@drawable/ic_launcher_foreground"</span>
    <span class="y">android:contentDescription</span>=<span class="s">"@null"</span> <span class="y">/&gt;</span>

<span class="y">&lt;string</span> <span class="y">name</span>=<span class="s">"age"</span><span class="y">&gt;</span>Âge : %1$d ans<span class="y">&lt;/string&gt;</span>
getString(R.string.age, <span class="nu">23</span>)""",
            [("android:text", "texte écrit dans le XML"),
             ("@string/metier", "texte lu dans strings.xml"),
             ("android:textColor", "couleur, par exemple #1E8E5A"),
             ("@drawable/nom", "image de res/drawable, sans extension"),
             ("getString(R.string.age, 23)", "remplace %1$d par 23")],
            """<span class="k">&lt;string</span> <span class="y">name</span>=<span class="s">"metier"</span><span class="k">&gt;</span>Développeuse Android<span class="k">&lt;/string&gt;</span>""",
            "Exemple · strings.xml"),
    ])
    steps = "".join([
        step(1, 1, "Créer le projet",
            "Chaque TP commence par un nouveau projet Android Studio, créé à partir d'un modèle.",
            ["Dans Android Studio, ouvrez <b>File › New › New Project</b>.",
             "Dans l'onglet <b>Phone and Tablet</b>, choisissez <b>Empty Views Activity</b>, puis <b>Next</b>.",
             "Name <code>Carte de visite</code>, Package name <code>com.example.cartedevisite</code>, Language <b>Kotlin</b>, Minimum SDK <b>API 24</b>, Build configuration language <b>Kotlin DSL</b>.",
             "Cliquez sur <b>Finish</b> et attendez la fin de la synchronisation Gradle."],
            ["Le modèle <b>Empty Activity</b>, juste à côté, utilise Jetpack Compose : ce n'est pas celui de ce cours.",
             "La première synchronisation peut prendre plusieurs minutes."],
            "<code>MainActivity</code> hérite de <code>AppCompatActivity</code> et appelle <code>setContentView(R.layout.activity_main)</code>. Le fichier <code>res/layout/activity_main.xml</code> existe."),
        step(1, 2, "Découvrir le projet généré",
            "Avant d'écrire l'écran, on lit ce qu'Android Studio a préparé. Le layout affiche « Hello World! ».",
            ["Vérifiez que la vue <b>Android</b> est sélectionnée dans le panneau de gauche.",
             "Retrouvez <code>AndroidManifest.xml</code>, <code>MainActivity.kt</code>, <code>res/layout/activity_main.xml</code> et <code>res/values/strings.xml</code>.",
             "Ouvrez <code>activity_main.xml</code> en mode <b>Split</b> : le code XML et l'aperçu sont côte à côte.",
             "Ouvrez <code>MainActivity.kt</code> et lisez <code>onCreate</code>."],
            ["Si vous voyez <code>setContent { }</code> et <code>@Composable</code>, le modèle est <b>Empty Activity</b> : fermez le projet et recréez-le avec <b>Empty Views Activity</b>."],
            "L'aperçu montre « Hello World! »."),
        step(1, 3, "Lancer l'appli",
            "On vérifie que le projet se lance avant de modifier l'écran.",
            ["Ouvrez <b>Device Manager</b>.",
             "Si la liste est vide, créez un téléphone virtuel (Pixel, dernière version d'Android proposée).",
             "Choisissez-le dans la barre d'outils, puis cliquez sur <b>Run ▶</b>."],
            ["Le premier démarrage de l'émulateur prend une à deux minutes."],
            "L'émulateur affiche « Hello World! »."),
        step(1, 4, "Écrire le nom et le métier",
            "On remplace le Hello World par deux textes, dans une colonne centrée.",
            ["Ouvrez <code>res/layout/activity_main.xml</code> et remplacez tout le contenu par un <code>LinearLayout</code> vertical, en <code>match_parent</code>, avec <code>android:gravity=\"center\"</code> et un padding de 24dp.",
             "Ajoutez un <code>TextView</code> d'id <code>tvNom</code>, texte « Salma Alami », 32sp, gras.",
             "Ajoutez un <code>TextView</code> d'id <code>tvMetier</code>, texte « Développeuse Android », 18sp, couleur <code>#1E8E5A</code>."],
            ["Un <code>TextView</code> a toujours <code>layout_width</code> et <code>layout_height</code>, ici <code>wrap_content</code>.",
             "L'espace de noms Android est sur la balise racine : <code>xmlns:android=\"http://schemas.android.com/apk/res/android\"</code>."],
            "L'aperçu centre le nom et le métier, le métier en vert."),
        step(1, 5, "Ajouter l'image",
            "Une carte de visite a un logo. On réutilise <code>ic_launcher_foreground</code>, déjà dans le projet.",
            ["Repérez <code>res/drawable/ic_launcher_foreground</code>.",
             "Au début du <code>LinearLayout</code>, avant le nom, ajoutez un <code>ImageView</code> de 120dp sur 120dp.",
             "Sa source est <code>@drawable/ic_launcher_foreground</code>, son fond <code>#073042</code>, sa description <code>@null</code> (image décorative).",
             "Donnez au nom une marge haute de 16dp."],
            ["Taille fixe : <code>android:layout_width=\"120dp\"</code> et la même hauteur.",
             "Fond : <code>android:background=\"#073042\"</code>."],
            "Le logo apparaît au-dessus du nom, sur un carré bleu foncé."),
        step(1, 6, "Ressources texte et âge calculé",
            "Les textes fixes vont dans <code>strings.xml</code>. L'âge est calculé par une fonction Kotlin, puis affiché dans un <code>TextView</code>.",
            ["Dans <code>strings.xml</code>, ajoutez <code>metier</code> (« Développeuse Android ») et <code>age</code> (« Âge : %1$d ans »).",
             "Dans le layout, le métier utilise <code>android:text=\"@string/metier\"</code>. Ajoutez un <code>TextView</code> d'id <code>tvAge</code> sous un espace (marge haute 32dp).",
             "À la fin de <code>MainActivity.kt</code>, en dehors de la classe, écrivez <code>calculerAge(anneeNaissance: Int): Int</code>.",
             "Dans <code>onCreate</code>, après <code>setContentView</code>, affichez l'âge pour l'année de naissance 2003."],
            ["Année en cours : <code>Calendar.getInstance().get(Calendar.YEAR)</code>.",
             "<code>getString(R.string.age, calculerAge(2003))</code> remplace <code>%1$d</code>."],
            "« Âge : 23 ans » s'affiche (en 2026)."),
        step(1, 7, "Une ligne de contact réutilisable",
            "L'e-mail et le téléphone ont la même forme : un libellé en gras, puis la valeur. Une fonction Kotlin prépare le texte ; deux rangées horizontales l'affichent.",
            ["Écrivez <code>formaterEmail(prenom, nom, domaine)</code> qui renvoie « prenom.nom@domaine » en minuscules. <code>domaine</code> vaut « exemple.ma » par défaut.",
             "Écrivez <code>texteLigne(libelle, valeur)</code> qui renvoie « libelle : valeur ». Le libellé sera mis en gras dans le XML, pas dans la chaîne : la fonction ne renvoie que la valeur, le libellé est dans le layout.",
             "Ajoutez deux <code>LinearLayout</code> horizontaux. Chacun contient un libellé en gras (« E-mail : », « Téléphone : ») et un <code>TextView</code> (<code>tvEmail</code>, <code>tvTel</code>).",
             "Dans <code>onCreate</code>, remplissez ces deux vues : e-mail calculé, téléphone « 06 12 34 56 78 »."],
            ["Minuscules : <code>prenom.lowercase()</code>.",
             "Valeur par défaut : <code>domaine: String = \"exemple.ma\"</code>."],
            "Les deux lignes correspondent à la maquette « Carte de visite »."),
        step(1, 8, "Relire et lancer",
            "On vérifie que le Kotlin et le XML vont ensemble, puis on lance l'appli.",
            ["<code>MainActivity</code> contient <code>onCreate</code>, et le fichier contient <code>calculerAge</code> et <code>formaterEmail</code> en dehors de la classe.",
             "Chaque <code>findViewById</code> utilise un id présent dans le XML.",
             "Relancez avec <b>Run ▶</b>."],
            ["Une ligne rouge est souvent un import manquant : <b>Alt + Entrée</b>."],
            "L'appli ressemble à la maquette « Carte de visite »."),
    ])
    defi = "Écrivez <code>initiales(prenom, nom)</code> qui renvoie par exemple <code>S.A.</code>. Affichez ces initiales en 48sp dans un <code>TextView</code> carré de 96dp, fond vert, <code>android:gravity=\"center\"</code> et <code>android:background</code> ovale (<code>@drawable</code> de forme <code>oval</code>), à la place de l'image."
    return android, steps, defi

def tp2():
    android = "".join([
        concept(1, "Button et setOnClickListener",
            "Un <code>Button</code> est un <code>TextView</code> cliquable. En Kotlin, <code>setOnClickListener { … }</code> exécute le bloc à chaque clic. C'est l'équivalent du paramètre <code>onClick</code> d'un bouton Compose.",
            """<span class="y">&lt;Button</span>
    <span class="y">android:id</span>=<span class="s">"@+id/btnLancer"</span>
    <span class="y">android:text</span>=<span class="s">"Lancer"</span> <span class="y">/&gt;</span>

btn.setOnClickListener {
    <span class="c">// exécuté à chaque clic</span>
}""",
            [("android:id", "pour retrouver le bouton"),
             ("android:text", "libellé du bouton"),
             ("setOnClickListener", "réaction au clic"),
             ("it", "la vue cliquée, si on en a besoin"),
             ("android:enabled", "false désactive le bouton")],
            """<span class="k">val</span> btn = findViewById&lt;<span class="y">Button</span>&gt;(R.id.btnLancer)
btn.setOnClickListener { lancerDe() }"""),
        concept(2, "L'état de l'écran : des propriétés",
            "Compose garde l'état avec <code>remember</code> et redessine l'écran tout seul. Avec les vues XML, l'état est une propriété de l'activité (<code>var lancers</code>, le dernier résultat). Après un changement, on met à jour les vues à la main : <code>textView.text = …</code>.",
            """<span class="k">private var</span> lancers = <span class="nu">0</span>

<span class="k">private fun</span> afficher() {
    tvResultat.text = <span class="s">"Vous avez obtenu <span class="t">$resultat</span>"</span>
    tvCompteur.text = <span class="s">"Lancers : <span class="t">$lancers</span>"</span>
}""",
            [("var dans l'activité", "valeur qui change pendant la vie de l'écran"),
             ("vue.text = …", "rafraîchit ce que l'utilisateur voit"),
             ("onCreate", "remet l'affichage initial"),
             ("rotation", "l'activité est recréée : les var repartent à zéro (corrigé au TP 4)"),
             ("une seule fonction afficher()", "évite d'oublier une vue")],
            """lancers = lancers + <span class="nu">1</span>
afficher()"""),
        concept(3, "Mettre à jour plusieurs vues",
            "Un clic peut changer plusieurs textes. On calcule d'abord les valeurs, puis on les écrit dans les <code>TextView</code>. Un <code>when</code> choisit le message selon la face.",
            """<span class="k">val</span> message = <span class="k">when</span> (face) {
    <span class="nu">6</span> -&gt; <span class="s">"Bravo, un 6 !"</span>
    <span class="nu">1</span> -&gt; <span class="s">"Pas de chance…"</span>
    <span class="k">else</span> -&gt; <span class="s">"Vous avez obtenu <span class="t">$face</span>"</span>
}
tvMessage.text = message""",
            [("when", "choisit un texte selon la face"),
             ("(1..6).random()", "entier au hasard entre 1 et 6"),
             ("tv.text = …", "remplace le texte précédent"),
             ("plusieurs findViewById", "une variable par vue, dans onCreate"),
             ("fonction lancer()", "le clic ne fait qu'appeler cette fonction")],
            """btnLancer.setOnClickListener { lancer() }"""),
    ])
    steps = "".join([
        step(2, 1, "Créer le projet",
            "Nouveau projet Views, comme au TP 1.",
            ["<b>File › New › New Project › Empty Views Activity</b>.",
             "Name <code>Lanceur de dé</code>, Package name <code>com.example.lanceurdede</code>, Kotlin, API 24, Kotlin DSL.",
             "<b>Finish</b>, puis attendez Gradle."],
            check="Le projet s'ouvre et <code>activity_main.xml</code> affiche Hello World."),
        step(2, 2, "Dessiner l'écran du dé",
            "Trois textes et un bouton, centrés.",
            ["<code>LinearLayout</code> vertical, <code>gravity=center</code>, padding 24dp.",
             "<code>TextView</code> <code>tvFace</code> : « ? », 80sp.",
             "<code>TextView</code> <code>tvMessage</code> : « Appuyez sur Lancer ».",
             "<code>Button</code> <code>btnLancer</code> : « Lancer », marge haute 16dp.",
             "<code>TextView</code> <code>tvCompteur</code> : « Lancers : 0 », marge haute 8dp."],
            ["Les faces du dé peuvent être les caractères ⚀ ⚁ ⚂ ⚃ ⚄ ⚅, rangés dans une liste."],
            "L'aperçu ressemble à la maquette « Au démarrage »."),
        step(2, 3, "Réagir au clic",
            "Le bouton tire une face et l'affiche. Le compteur n'est pas encore là.",
            ["Dans <code>onCreate</code>, récupérez <code>tvFace</code>, <code>tvMessage</code> et <code>btnLancer</code>.",
             "Au clic, tirez <code>(1..6).random()</code>.",
             "Affichez la face (chiffre ou caractère) et un message."],
            ["<code>setOnClickListener</code> se place après les <code>findViewById</code>."],
            "Chaque clic change la face."),
        step(2, 4, "Compter les lancers et choisir le message",
            "Une propriété <code>lancers</code> mémorise le nombre de clics. <code>when</code> choisit la phrase.",
            ["Déclarez <code>private var lancers = 0</code> dans l'activité.",
             "Écrivez <code>message(face: Int): String</code> avec un <code>when</code> : 6, 1, et les autres cas.",
             "Écrivez <code>lancer()</code> : incrémente <code>lancers</code>, tire la face, met à jour les trois <code>TextView</code>.",
             "Le clic appelle <code>lancer()</code>."],
            ["Le message du cas général utilise <code>$face</code>.",
             "Si une face peut manquer, un <code>Int?</code> et <code>face?.let { … } ?: \"…\"</code> illustrent les valeurs nulles du rappel Kotlin."],
            "Après trois clics, le compteur affiche « Lancers : 3 »."),
        step(2, 5, "Code complet et test",
            "On relance et on vérifie les cas du <code>when</code>.",
            ["Relisez : propriétés, <code>lancer</code>, <code>message</code>, ids identiques au XML.",
             "Lancez l'appli et cliquez plusieurs fois."],
            check="L'écran correspond aux maquettes. Tournez le téléphone : le compteur revient à 0. C'est normal pour l'instant, le TP 4 montre comment le garder."),
    ])
    defi = "Ajoutez un second dé : deux <code>TextView</code> de faces. Un clic lance les deux, affiche le total, et « Double ! » quand les deux faces sont identiques."
    return android, steps, defi

def tp3():
    android = "".join([
        concept(1, "EditText : saisir du texte",
            "Un <code>EditText</code> est un champ de saisie. On lit <code>editText.text.toString()</code>. À chaque frappe, <code>addTextChangedListener</code> prévient l'activité : c'est ainsi que la table se met à jour sans bouton.",
            """champ.addTextChangedListener(<span class="k">object</span> : <span class="y">TextWatcher</span> {
    <span class="k">override fun</span> afterTextChanged(s: <span class="y">Editable</span>?) { calculer() }
    <span class="k">override fun</span> beforeTextChanged(s: <span class="y">CharSequence</span>?, a: <span class="y">Int</span>, b: <span class="y">Int</span>, c: <span class="y">Int</span>) {}
    <span class="k">override fun</span> onTextChanged(s: <span class="y">CharSequence</span>?, a: <span class="y">Int</span>, b: <span class="y">Int</span>, c: <span class="y">Int</span>) {}
})""",
            [("android:hint", "indication dans le champ vide"),
             ("text.toString()", "le texte saisi"),
             ("afterTextChanged", "après chaque modification"),
             ("android:inputType", "type de clavier"),
             ("erreur sous le champ", "un TextView à part, pas une exception affichée brute")],
            """<span class="y">&lt;EditText</span>
    <span class="y">android:id</span>=<span class="s">"@+id/etNombre"</span>
    <span class="y">android:hint</span>=<span class="s">"Nombre entre 1 et 100"</span>
    <span class="y">android:inputType</span>=<span class="s">"number"</span> <span class="y">/&gt;</span>"""),
        concept(2, "Clavier numérique",
            "<code>android:inputType=\"number\"</code> ouvre le clavier des chiffres. On convertit avec <code>toInt()</code>, dans un <code>try/catch</code> : une saisie vide ou hors limites ne doit pas planter.",
            """<span class="k">val</span> n = <span class="k">try</span> { texte.toInt() } <span class="k">catch</span> (e: <span class="y">NumberFormatException</span>) { <span class="k">null</span> }""",
            [("number", "chiffres entiers"),
             ("numberDecimal", "chiffres et virgule"),
             ("text", "clavier habituel"),
             ("toInt()", "plante si le texte n'est pas un entier"),
             ("null", "signale une saisie inutilisable")],
            """<span class="k">if</span> (n == <span class="k">null</span> || n !in <span class="nu">1</span>..<span class="nu">100</span>) afficherErreur() <span class="k">else</span> afficherTable(n)"""),
        concept(3, "Switch : une option oui / non",
            "Un <code>Switch</code> (ou <code>SwitchMaterial</code>) est un interrupteur. <code>isChecked</code> dit s'il est activé. <code>setOnCheckedChangeListener</code> réagit au changement. Ici, il inverse l'ordre de la table.",
            """interrupteur.setOnCheckedChangeListener { _, coche -&gt;
    decroissant = coche
    calculer()
}""",
            [("android:text", "libellé à côté de l'interrupteur"),
             ("isChecked", "true si activé"),
             ("setOnCheckedChangeListener", "à chaque bascule"),
             ("_ ", "le bouton, inutile ici"),
             ("recalculer", "la table dépend du nombre ET de l'option")],
            """<span class="y">&lt;com.google.android.material.switchmaterial.SwitchMaterial</span>
    <span class="y">android:id</span>=<span class="s">"@+id/swDecroissant"</span>
    <span class="y">android:text</span>=<span class="s">"Ordre décroissant"</span> <span class="y">/&gt;</span>"""),
        concept(4, "L'état au même endroit",
            "En Compose, on remonte l'état vers le parent. Ici, l'activité est ce parent : le nombre saisi et l'option décroissante vivent dans <code>onCreate</code> et ses fonctions. Les vues ne calculent rien ; elles affichent ce que <code>calculer()</code> leur donne. Une seule fonction relit le champ, le switch, et écrit le résultat.",
            """<span class="k">private fun</span> calculer() {
    <span class="k">val</span> texte = etNombre.text.toString()
    <span class="k">val</span> decroissant = swDecroissant.isChecked
    <span class="c">// remplir tvTable ou tvErreur</span>
}""",
            [("une fonction calculer()", "appelée par le champ et par le switch"),
             ("vues en propriétés lateinit", "évite de rappeler findViewById"),
             ("TextView erreur", "visible seulement si la saisie est mauvaise"),
             ("View.GONE", "retire la vue ; INVISIBLE garde la place"),
             ("pas de calcul dans le XML", "le XML décrit, le Kotlin décide")],
            """tvErreur.visibility = <span class="k">if</span> (ok) <span class="y">View</span>.GONE <span class="k">else</span> <span class="y">View</span>.VISIBLE"""),
        concept(5, "Faire défiler",
            "Une table peut être plus haute que l'écran. On enveloppe le contenu dans un <code>ScrollView</code> (un seul enfant) ou on met le texte de la table dans un <code>TextView</code> à l'intérieur de ce <code>ScrollView</code>.",
            """<span class="y">&lt;ScrollView</span>
    <span class="y">android:layout_width</span>=<span class="s">"match_parent"</span>
    <span class="y">android:layout_height</span>=<span class="s">"0dp"</span>
    <span class="y">android:layout_weight</span>=<span class="s">"1"</span><span class="y">&gt;</span>
    <span class="y">&lt;TextView</span> <span class="y">android:id</span>=<span class="s">"@+id/tvTable"</span> <span class="y">…</span> <span class="y">/&gt;</span>
<span class="y">&lt;/ScrollView&gt;</span>""",
            [("ScrollView", "défilement vertical"),
             ("un seul enfant direct", "souvent un LinearLayout"),
             ("layout_weight", "prend la place restante dans un LinearLayout"),
             ("0dp + weight", "hauteur calculée par le poids"),
             ("android:scrollbars", "affiche la barre de défilement")],
            """<span class="c">// le champ et le switch restent hors du ScrollView, toujours visibles</span>"""),
    ])
    steps = "".join([
        step(3, 1, "Créer le projet",
            "Nouveau projet Views.",
            ["<b>Empty Views Activity</b>, Name <code>Table</code>, package <code>com.example.table</code>, Kotlin, API 24."],
            check="Le projet compile."),
        step(3, 2, "Écrire la logique en Kotlin",
            "D'abord les fonctions pures, sans interface : elles seront testables dans la tête avant d'être branchées.",
            ["Écrivez <code>construireTable(n: Int, decroissant: Boolean): String</code>.",
             "La boucle parcourt les i tels que <code>n * i &lt;= 100</code>, dans l'ordre demandé.",
             "Chaque ligne a la forme « n x i = résultat », les lignes sont jointes par un saut de ligne.",
             "Écrivez <code>lireNombre(texte: String): Int?</code> : <code>toInt()</code> dans un try, <code>null</code> si ce n'est pas un entier ou si la valeur n'est pas entre 1 et 100."],
            ["Plage décroissante : <code>(max downTo 1)</code>.",
             "<code>lignes.joinToString(\"\\n\")</code>."],
            "Pour 7 croissant, la première ligne est « 7 x 1 = 7 » et la dernière « 7 x 14 = 98 »."),
        step(3, 3, "Le champ et le message d'erreur",
            "Le layout contient le titre, le champ, un texte d'erreur et l'emplacement de la table.",
            ["<code>EditText</code> <code>etNombre</code>, hint « Nombre entre 1 et 100 », <code>inputType=number</code>.",
             "<code>TextView</code> <code>tvErreur</code>, couleur rouge, <code>visibility=gone</code> au départ.",
             "Dans <code>onCreate</code>, un <code>TextWatcher</code> appelle <code>calculer()</code>."],
            ["<code>afterTextChanged</code> suffit ; les deux autres méthodes restent vides."],
            "Taper « abc » est impossible avec le clavier numérique ; effacer le champ affiche l'erreur, sans plantage."),
        step(3, 4, "L'option décroissante",
            "Le switch relance le même calcul.",
            ["Ajoutez <code>SwitchMaterial</code> <code>swDecroissant</code>, texte « Ordre décroissant ».",
             "Son listener appelle <code>calculer()</code>.",
             "<code>calculer</code> lit <code>isChecked</code> et passe le booléen à <code>construireTable</code>."],
            ["Import : placez le curseur sur <code>SwitchMaterial</code> et <b>Alt + Entrée</b>."],
            "Activer le switch inverse l'ordre sans ressaisir le nombre."),
        step(3, 5, "Assembler et faire défiler",
            "La table longue défile ; le champ reste visible.",
            ["Placez <code>tvTable</code> dans un <code>ScrollView</code> de poids 1.",
             "<code>calculer</code> écrit la table ou masque <code>tvTable</code> et montre <code>tvErreur</code>.",
             "Lancez l'appli : 7, puis le switch, puis une valeur 0 et une valeur 101."],
            check="Les maquettes « Table de 7 » et l'erreur de saisie sont reproduites. L'appli ne plante pas."),
    ])
    defi = "Ajoutez un second <code>Switch</code> « Résultats pairs seulement ». Dans la boucle de <code>construireTable</code>, passez au tour suivant avec <code>continue</code> quand <code>n * i</code> est impair."
    return android, steps, defi

print("helpers ok", len(tp1()[0]), len(tp2()[1]), len(tp3()[1]))
