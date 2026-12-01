# Cours : Fonctions d'une variable réelle et modélisation du signal
**BTS CIEL 2ᵉ année – Mathématiques**

---

## 1. Parité et périodicité d'un signal

### 1.1. Parité
Soit $f$ une fonction définie sur un ensemble $D_f$ symétrique par rapport à $0$ (pour tout $x \in D_f$, $-x \in D_f$).

* **Fonction paire :** pour tout $x \in D_f$, $f(-x) = f(x)$.
  * *Interprétation graphique :* dans un repère orthogonal, la courbe $\mathcal{C}_f$ est symétrique par rapport à l'**axe des ordonnées** $(Oy)$.
  * *Exemples :* $x \mapsto \cos(x)$, $x \mapsto x^2$, $x \mapsto |x|$.
* **Fonction impaire :** pour tout $x \in D_f$, $f(-x) = -f(x)$.
  * *Interprétation graphique :* la courbe $\mathcal{C}_f$ est symétrique par rapport à l'**origine** $O$.
  * *Exemples :* $x \mapsto \sin(x)$, $x \mapsto \tan(x)$, $x \mapsto \arctan(x)$, $x \mapsto x^3$.

> **Remarque :** La majorité des fonctions ne sont ni paires, ni impaires (par exemple $x \mapsto \sin(x) + \cos(x)$).

### 1.2. Périodicité et grandeurs physiques d'un signal
* **Définition :** Une fonction $f$ est dite **périodique** s'il existe un réel strictement positif $T$ tel que, pour tout $t \in D_f$ :
  $$f(t + T) = f(t)$$
  Le plus petit réel $T > 0$ vérifiant cette propriété est appelé la **période** de $f$.
* **Interprétation graphique :** La courbe s'obtient en répétant indéfiniment un motif élémentaire de largeur $T$ par translations horizontales de vecteurs $k T\,\vec{\imath}$ ($k \in \mathbb{Z}$).
* **Vocabulaire du traitement du signal :** Pour un signal sinusoïdal $s(t) = A\sin(\omega t + \varphi)$ :
  * $A > 0$ : **amplitude** (en $\text{V}$ ou $\text{A}$ selon la grandeur) ;
  * $\omega > 0$ : **pulsation** (en $\text{rad}\cdot\text{s}^{-1}$) ;
  * $f = \dfrac{\omega}{2\pi}$ : **fréquence** (en $\text{Hz}$) ;
  * $T = \dfrac{1}{f} = \dfrac{2\pi}{\omega}$ : **période** (en $\text{s}$) ;
  * $\varphi$ : **phase à l'origine** (en $\text{rad}$).

---

## 2. Fonctions de référence : tangente et arctangente

### 2.1. Fonction tangente
* **Définition :** Pour tout réel $x \notin \left\{\frac{\pi}{2} + k\pi,\ k \in \mathbb{Z}\right\}$, on pose :
  $$\tan(x) = \frac{\sin(x)}{\cos(x)}$$
* **Propriétés :**
  * La fonction $\tan$ est **impaire** : $\tan(-x) = -\tan(x)$.
  * La fonction $\tan$ est **$\pi$-périodique** : $\tan(x + \pi) = \tan(x)$.
  * Elle est strictement croissante sur chaque intervalle $\left]-\frac{\pi}{2} + k\pi\,; \frac{\pi}{2} + k\pi\right[$.
  * $\lim_{x \to -\frac{\pi}{2}^+} \tan(x) = -\infty$ et $\lim_{x \to \frac{\pi}{2}^-} \tan(x) = +\infty$ (asymptotes verticales).
* **Dérivée :** Sur son ensemble de définition, la fonction $\tan$ est dérivable et :
  $$(\tan x)' = \frac{1}{\cos^2(x)} = 1 + \tan^2(x)$$

### 2.2. Fonction arctangente
* **Définition :** La fonction tangente réalise une bijection de $\left]-\frac{\pi}{2}\,; \frac{\pi}{2}\right[$ sur $\mathbb{R}$. Sa fonction réciproque est appelée **arctangente**, notée $\arctan$ :
  $$\text{Pour } x \in \mathbb{R} \text{ et } y \in \left]-\frac{\pi}{2}\,; \frac{\pi}{2}\right[, \qquad y = \arctan(x) \iff x = \tan(y)$$
* **Propriétés :**
  * Ensemble de définition : $\mathbb{R}$. Ensemble image : $\left]-\frac{\pi}{2}\,; \frac{\pi}{2}\right[$.
  * La fonction $\arctan$ est **impaire** : $\arctan(-x) = -\arctan(x)$.
  * Elle est strictement croissante sur $\mathbb{R}$ et $\arctan(0) = 0$.
  * **Limites aux bornes :**
    $$\lim_{x \to -\infty} \arctan(x) = -\frac{\pi}{2} \qquad \text{et} \qquad \lim_{x \to +\infty} \arctan(x) = +\frac{\pi}{2}$$
    La courbe admet deux asymptotes horizontales d'équations $y = -\frac{\pi}{2}$ et $y = \frac{\pi}{2}$.
* **Valeurs remarquables :**

| $x$ | $0$ | $\frac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ |
|---|---|---|---|---|
| $\arctan(x)$ | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ |

* **Dérivée :** La fonction $\arctan$ est dérivable sur $\mathbb{R}$ et :
  $$(\arctan x)' = \frac{1}{1 + x^2}$$
  Si $u$ est une fonction dérivable sur un intervalle $I$, alors $\arctan(u)$ est dérivable sur $I$ et :
  $$\big(\arctan(u(x))\big)' = \frac{u'(x)}{1 + \big(u(x)\big)^2}$$

---

## 3. Dérivation des fonctions composées en traitement du signal

### 3.1. Dérivées des fonctions sinusoïdales déphasées
Pour tous réels $\omega$ et $\varphi$, les fonctions $t \mapsto \cos(\omega t + \varphi)$ et $t \mapsto \sin(\omega t + \varphi)$ sont dérivables sur $\mathbb{R}$ :
$$\frac{\text{d}}{\text{d}t}\Big(\cos(\omega t + \varphi)\Big) = -\omega \sin(\omega t + \varphi)$$
$$\frac{\text{d}}{\text{d}t}\Big(\sin(\omega t + \varphi)\Big) = \omega \cos(\omega t + \varphi)$$

> **Application en électronique :**
> * Condensateur de capacité $C$ : $i(t) = C \dfrac{\text{d}u_C(t)}{\text{d}t}$.
> * Bobine d'inductance $L$ : $u_L(t) = L \dfrac{\text{d}i(t)}{\text{d}t}$.

### 3.2. Dérivées produit avec $\tan$ et $\arctan$
À l'aide de la formule $(u \cdot v)' = u'v + uv'$, on obtient :
* Pour $x \in \left]-\frac{\pi}{2}\,; \frac{\pi}{2}\right[$ :
  $$\big(x \tan x\big)' = \tan x + x(1 + \tan^2 x) = \tan x + \frac{x}{\cos^2 x}$$
* Pour $x \in \mathbb{R}$ :
  $$\big(x \arctan x\big)' = \arctan x + \frac{x}{1 + x^2}$$

---

## 4. Décomposition en éléments simples (vers la transformée de Laplace)

### 4.1. Objectif en traitement du signal
Lors de l'étude d'un système linéaire (filtre RC, circuit RLC, asservissement) via la **transformée de Laplace**, la réponse du système dans le domaine symbolique s'exprime souvent comme une **fonction rationnelle** :
$$F(p) = \frac{N(p)}{D(p)}$$
Pour retrouver le signal temporel $f(t)$ (l'**original** de $F(p)$), on décompose $F(p)$ en une somme de fractions plus simples dont les originaux figurent dans le formulaire de Laplace.

### 4.2. Tableau des originaux usuels (rappel)

| Transformée $F(p)$ | Original temporel $f(t)$ pour $t \ge 0$ |
|---|---|
| $\dfrac{1}{p}$ | $1$ (échelon unité) |
| $\dfrac{1}{p + a}$ | $\mathrm{e}^{-at}$ |
| $\dfrac{1}{(p + a)^2}$ | $t\,\mathrm{e}^{-at}$ |
| $\dfrac{\omega}{p^2 + \omega^2}$ | $\sin(\omega t)$ |
| $\dfrac{p}{p^2 + \omega^2}$ | $\cos(\omega t)$ |

### 4.3. Méthode de décomposition (la forme étant donnée)

#### Cas 1 : Pôles simples distincts
On souhaite déterminer $a$ et $b$ tels que :
$$\frac{6}{p(p+3)} = \frac{a}{p} + \frac{b}{p+3}$$

* **Méthode par réduction au même dénominateur :**
  $$\frac{a}{p} + \frac{b}{p+3} = \frac{a(p+3) + bp}{p(p+3)} = \frac{(a+b)p + 3a}{p(p+3)}$$
  Par identification des numérateurs pour tout $p$ :
  $$\begin{cases} a + b = 0 \\ 3a = 6 \end{cases} \iff \begin{cases} a = 2 \\ b = -2 \end{cases}$$
* **Conclusion (original) :** $F(p) = \dfrac{2}{p} - \dfrac{2}{p+3}$, d'où pour $t \ge 0$ : $f(t) = 2 - 2\mathrm{e}^{-3t} = 2\left(1 - \mathrm{e}^{-3t}\right)$.

#### Cas 2 : Pôle double
On souhaite déterminer $a$ et $b$ tels que :
$$\frac{2p + 5}{(p+1)^2} = \frac{a}{p+1} + \frac{b}{(p+1)^2}$$
En réduisant au même dénominateur :
$$\frac{a(p+1) + b}{(p+1)^2} = \frac{ap + (a+b)}{(p+1)^2}$$
Par identification : $a = 2$ et $a + b = 5 \implies b = 3$.
D'où $f(t) = 2\mathrm{e}^{-t} + 3t\mathrm{e}^{-t}$ pour $t \ge 0$.