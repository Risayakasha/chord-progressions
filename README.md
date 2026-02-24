# musical-generator

## What's this?

>[!NOTE]
>This is not AI.
>The generation is algorithmic

In this project i'm learning to code through exploration of generative art, more precisely generative music.

For now it's just a chord progression generator.
The output is formated for [Strudel.cc](https://strudel.cc/) notation, so you can copy-paste it to enjoy the beauty of algorithmically picked chords!

**Chord Names:**
>G SUS2, D DIM, C MAJ9, G MIN7

**Strudel notation:**
>note("<[g3, a3, d3] [d3, f3, g#3] [c3, e3, g3, b3, d4] [g3, a#3, d3, f3]>").sound("piano")

## How it works
* Constants define musical rules  (i.e. Notes, Scales, Chords, Modes). <sub>see *theory_const.py*</sub>
* Data classes derive particular musical elements (e.g. A min Chord, B major Scale, Lydian Mode). <sub>see *theory_derived.py*</sub>
* Filters evaluate chords based on context. <sub>see *filters.py*</sub>
* Score determines probabilistic selection. <sub>see *progression_engine.py*</sub>
   
## Features

### Chord choise

It's not completely random:
Each candidate chord is evaluated using a set of **weighted musical rules**.\
**The more rules a chord satisfies, the higher its score** — and the more likely it is to be selected.

The ***spice*** comes from borrowed chords (i.e. chord not from original scale you chose).
That allows for "wrong" chords to appear with some chance.

>You can read a bit more about the "rules" inside *filters.py*

### Paste and play

I decided to use [Strudel.cc](https://strudel.cc/) for hearing out those bytes.
For now you have to copy-paste the output by hands :(

## How to use it
### You just need python
#### hurray or boohoo is for you to decide

Open *main.py* inside the root directory and run the code, generated progression is printed in the terminal. no UI for now :(

### Configuration

You can change the [Key](https://en.wikipedia.org/wiki/Key_(music)) of the progression inside *main.py*\
And play around with filter weights inside *filters.py*, that will affect the probabilities of the chords to appear.

## Plans

I've put some frowning smilies in here, but they are temporary. 
The project is at a very early stage

### I intend to add more features:
* Generating rhythm
* Generating melody
* Some more complex musical "rules"
* UI and the ability to play the music without leaving an app
* Put labels onto things, so you can actually learn some music theory while using it!
