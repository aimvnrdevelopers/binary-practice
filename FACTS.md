# Binary Practice – Facts (single source of truth)

Last updated: 2026-12-02
App version live on Google Play: **1.1.0 (build 4)**. This file describes 1.1.0.
Next release: 1.2.0 (build 5). Its changes are in section 13 and are **not** copied to any page until 1.2 is live.

> Rule: website, Play Store listing, blog posts and every other page copy their facts from this file.
> If the app changes, update this file first.
> Lines marked with the bold word CONFIRM in square brackets could not be verified from the code. Owner must check and then remove the marker.
> Everything else was checked against the source code of 1.1.0 on 2026-12-02.
> Numbers marked **(tunable)** are set in one place in the code and may change in a later version. Do not copy them to pages that are not rebuilt at each release.

---

## 1. Identity

- **App name:** Binary Practice (exact spelling and capitalisation, everywhere)
- **One-line definition:** Binary Practice is a free Android game to practice converting numbers between binary, octal, decimal and hexadecimal.
- **Short definition (for descriptions):** Practise converting numbers between binary, octal, decimal and hexadecimal. Race the clock, race a bot through six levels, or challenge a friend on one phone.
- **Developer name:** AIM-VNR
- **Contact email:** aimvnr.developers@gmail.com
- **Android package name:** in.aimvnr.binary_practice
- **Play Store URL:** https://play.google.com/store/apps/details?id=in.aimvnr.binary_practice
- **Website:** https://aimvnrdevelopers.github.io/binary-practice/ (GitHub Pages, repo `binary-practice`)
- **Privacy policy URL:** https://aimvnrdevelopers.github.io/aim-vnr-legal/binary-practice/privacy-policy.html
- **Target users:** students learning number systems, computer science students, programmers, and anyone who wants to practise conversions.
- **Age:** rated 3+ in the store rating, recommended for 13 and over (stated in the privacy policy). The app is not directed at children.

## 2. Platform, price, requirements

- **Platform:** Android only (Google Play). No iOS or web version.
- **Price:** Free to download and play. Shows ads through Google AdMob.
- **Optional subscription:** **Go Ad-Free** (monthly or yearly plan). Price in India on Google Play: **₹49 per month** and **₹499 per year**. Other countries can differ, and Google Play always shows the exact price before the player subscribes. Pages may show only these two India prices (they are also in config.yml as `price_monthly` and `price_yearly`; change both when Play Console changes). Details in section 9.
- **Other in-app purchases:** none. Go Ad-Free is the only purchase.
- **Account or sign-in:** Not needed. There are no accounts.
- **Own servers:** None. The app has no backend of its own.
- **Works offline:** Yes. Questions are generated on the phone, so every game works without internet. Ads, the consent form and purchases need an internet connection.
- **Languages in the app:** English only.
- **Screen orientation:** Portrait only (the app locks to portrait). The website and listing must never say the app works in landscape.
- **Tablets:** The layout scales up on larger screens and tablets, in portrait.
- **Screen stays on** while a game or a result screen is showing.
- **Text size:** the text follows the phone's text size setting. Do not claim a maximum percentage (for example "up to 200%"); it was not verified.

## 3. Number systems and conversions

- **Number systems (4):** binary (base 2), octal (base 8), decimal (base 10), hexadecimal (base 16).
- **Conversions:** all 12 directions between two different systems (for example BIN → HEX, HEX → DEC, DEC → BIN).
- **Largest number the app can ask:** up to 4,294,967,295 is supported by the code, but the actual questions are capped by level (section 5).
- **Numbers 0 and 1** are never asked in the normal modes (too trivial in every system). Vs Computer level R may ask 0, because its range starts at 0 (section 4.4).
- **How the player answers:** by default with the app's own keypad that shows only the valid digits for the answer's number system. The player can switch to the phone's own keyboard in Settings (not in Vs Friend).
- **Wrong digits:** the field turns red. The player fixes them with Backspace (hold Backspace to clear everything).
- **Leading zeros:** the answer field accepts up to **8** leading zeros that do not use up room for the real digits. Answers are checked by value, so leading zeros never make a right answer wrong.

## 4. Game modes

The home screen has these entries: **Single Player** ("Play and improve your skills"), **Multi Player** ("Challenge with others"), **Training** ("Learn and practice"), **Settings & Info** ("Preferences, rules and more").

### 4.1 Single Player (4 games)

**Per Question 10s**
- 10 seconds for each question.
- The game ends when a question runs out of time. A wrong digit only turns the field red; the clock keeps running while the player fixes it.
- Questions start easy and get harder as the player answers correctly, up to Level 3 (Medium).
- Answers are never longer than 8 digits.
- Quick answers earn bonus points.
- When the game ends, a "Watch a video to continue" button may appear: the same question again with a fresh 10 seconds, once per game. It only shows when a video ad is ready. Watching is optional.
- Best score is saved on the phone.

**Minute Challenge**
- One 60-second clock for the whole game. The last 10 seconds are marked.
- The player answers as many questions as possible.
- The question stays until it is answered right.
- Questions get harder quickly, up to Level 4 (Hard).
- When time is up, a "Watch a video for +15 seconds" button may appear: same question again with 15 extra seconds, once per game. Only shows when a video ad is ready. Watching is optional.
- Best score is saved on the phone.

**Questions Challenge**
- The player chooses 10, 20 or 50 questions.
- A live stopwatch shows the time while playing. It is for information only; there is no time limit.
- Difficulty rises across the whole game, up to Level 4 (Hard).
- Result screen shows: Score, First attempt (shown as, for example, 8/10), Accuracy, Best streak and Time.
- Best score is saved on the phone.

**No Rules**
- No timer and no limit on questions.
- The player taps Stop when done.
- Questions get harder as the player answers correctly, up to Level 4 (Hard).
- Best score is saved on the phone.

### 4.2 Training

- The player picks which conversions to practise and the level. A custom number range (minimum and maximum) can also be set.
- No timer. No score is saved. Training never changes the high scores.
- A checkpoint appears every **35** questions and shows accuracy for the last block of questions and for the whole session.
- On the checkpoint, the button says "Watch ad to continue". The ad plays, and when it is closed the session continues. If no ad is available, the button is a plain "Continue". Stop ends the session with a summary.
- Training has no question limit. Only Stop ends it.
- With Go Ad-Free there is no ad on the checkpoint.

### 4.3 Multi Player

Tapping Multi Player opens a choice screen with two options: **Vs Computer** ("Beat the bot, level by level") and **Vs Friend** ("Two players, one screen").

### 4.4 Vs Computer

- One player against a bot. Both get **the same questions in the same order**.
- A game lasts **2 minutes**. Whoever solves more questions wins. The same number is a draw.
- **Six levels**, played in this order: G **Grasshopper**, L **Lizard**, O **Octopus**, R **Raccoon**, Y **Yellow Baboon**, then the special level **GLORY**. The first five letters spell GLORY.
- Each level G to Y has a **points bar of 100**. A win adds points for each solved question, a draw adds half (rounded down), a loss adds nothing. A single game adds at most 50 points (half of a bar), so every level needs at least two games. When the bar is full the level is completed. Points per question rise with the level **(tunable)**.
- The bot is stronger at each step. Its strength is tuned per level **(tunable)**.
- **GLORY** has no points bar and a picture of a skull. The player chooses the conversions and the number range on a configuration screen, as in Training. The bot is the strongest.
- **Which levels are open:** the first level (Grasshopper) is open from the start. A level opens when the level before it is completed. GLORY opens when G, L, O, R and Y are all completed. With **Go Ad-Free**, every level is open at once.
- If a Go Ad-Free subscription ends: levels the player completed stay open, the others lock again.
- Progress is saved on the phone only. A player who deletes the app loses it.
- Wrong digits only turn the field red. They cost no time and no points.
- The clock and the bot stop while the game is paused (exit question open, app in the background).
- After a game the player can go to the next level, play a rematch with new questions, or go back to the roadmap. GLORY shows Wins and Best solved.
- Vs Computer follows the Answer input setting: the app keypad or the phone's own keyboard.

What each level asks (decimal value ranges):

| Level | Conversions | Range |
|---|---|---|
| G Grasshopper | BIN → DEC | 1 to 31 |
| L Lizard | OCT → BIN, BIN → OCT, HEX → BIN, BIN → HEX | up to the Hard cap of each conversion (section 5) |
| L Lizard | DEC → BIN | 0 to 31 |
| O Octopus | HEX → OCT, OCT → HEX | up to the Hard cap of each conversion |
| R Raccoon | DEC → BIN, DEC → OCT, DEC → HEX | 0 to 256 |
| Y Yellow Baboon | BIN → DEC | 32 to 1023 |
| Y Yellow Baboon | OCT → DEC, HEX → DEC | 64 to 999 |
| GLORY | the player's choice | the player's choice |

### 4.5 Vs Friend

This is the Multi Player of version 1.0.

- Two players share one phone. The phone is placed between them. The top half is turned to face the top player.
- Before the start, players choose the conversions and a level. They can type player names (optional).
- Both players get the same questions, each in their own order.
- Tug-of-war rule: each correct answer pulls the bar one step towards that player. A correct answer from the other player pulls it back.
- A player wins by getting **5** correct answers ahead.
- Every 10 correct answers a player gives lowers their own required margin by 1, down to a minimum of 3. This is not a setting.
- If the app goes to the background, the game pauses until Resume is tapped.
- To leave during the game, both players are asked "Are you sure you want to exit?". Either can cancel.
- Vs Friend always uses the app keypad. The phone's own keyboard is not available there.

## 5. Levels and difficulty

- **Four difficulty levels:** 1 Beginner, 2 Easy, 3 Medium, 4 Hard. (These are not the same thing as the six Vs Computer levels.)
- **Highest difficulty level per mode:** Per Question 10s = Level 3 (Medium). All other modes, Vs Computer included = Level 4 (Hard).
- **Maximum answer length:** 8 digits in Per Question 10s. 16 digits in all other modes.
- **Largest number asked (decimal value), by conversion type and level:**

| Conversion type | Beginner | Easy | Medium | Hard |
|---|---|---|---|---|
| Binary ↔ Octal, Binary ↔ Hex | 15 | 255 | 4095 | 65535 |
| Octal ↔ Hex | 63 | 511 | 4095 | 32767 |
| Binary ↔ Decimal | 15 | 63 | 255 | 1023 |
| Octal ↔ Decimal | 63 | 255 | 1023 | 4095 |
| Hex ↔ Decimal | 31 | 255 | 1023 | 4095 |

(These values are **tunable** and may change in later versions. The Training custom range can go up to 65535.)

## 6. Scoring and result terms

- **Score:** every correct answer scores points. Harder conversions and higher levels are worth more.
- **Speed bonus:** in Per Question 10s, quick answers add bonus points.
- **Streak:** answers right on the first attempt build a streak that adds more points. A mistake ends the streak.
- **Reduced points after a mistake:** a question answered right only after a mistake earns only part of the points. The exact share is **tunable** (it was half in version 1.0).
- **First attempt:** a question answered right on the first try. In Questions Challenge it is shown as "right first time / total questions" (for example 8/10).
- **Accuracy:** percentage of questions answered right on the first attempt.
- **Best streak:** the most first-attempt correct answers in a row.
- **Time:** total time (shown in Questions Challenge).
- **Best score:** the best score for each single player mode is saved on the phone only.
- **Vs Computer** does not use these scores. Its result is win, draw or loss, and points in the level bar (section 4.4).

## 7. Settings

- **Theme (3):** **Hacker** (glowing green on a dark teal backdrop, the former "Neon" theme), **Freeze** (icy cyan on a deep navy backdrop), **Neon Mixtape** (electric violet). Every screen follows the chosen theme. Players who chose "Neon" before keep it as Hacker.
- **Answer input:** Keypad (default) or Keyboard.
- **Keypad size:** Small, Medium (default), Large.
- **Keypad position:** Both (default), Left, Right.
- **Sound:** on / off ("Sound effects during play").
- **Vibration:** on / off ("Vibrate on key presses and answers").
- **Go Ad-Free:** opens the Go Ad-Free sheet (section 9).
- **Info section:** About, How to play, Privacy Policy, Terms & Conditions.
- **Privacy options:** "Review or change your ad choices". Shown only in regions where an ad-consent choice is required (EEA, UK, Switzerland and similar).

## 8. Ads, analytics and privacy (must always match the privacy policy)

- **Ad provider:** Google AdMob.
- **Ad types:**
  - **Banner ads** on the Home, Single Player choice, Multi Player choice and Vs Computer level screens.
  - **Native ads** on several menu and result screens (for example Single Player choice, Questions Challenge setup, result screens, Multi Player choice, How to play, About, Training checkpoint).
  - **Full-screen ads between games**, shown when a player leaves a result screen. They are limited: none in the first games after install, none after very short games, a quiet period after any full-screen ad, and a cap per session **(tunable)**.
  - **App-open ad** when the app starts, no more often than every few hours **(tunable)**.
  - **Optional rewarded videos:** revive in Per Question 10s, +15 seconds in Minute Challenge, continue after a Training checkpoint.
- **No banner or native ads on game screens while playing.** In Vs Friend and Vs Computer a full-screen ad can show **after** a game when it is due, never during play.
- **Rewarded videos are always optional.** The player chooses to watch.
- **Consent:** in the EEA, UK, Switzerland and other regions where required, the app asks for consent (Google's User Messaging Platform) before showing ads. It can be changed later from "Privacy options" in Settings & Info.
- **Analytics:** the app uses Firebase Analytics. It follows the player's consent choice and starts off until the choice is known. It contains no name, email or account data.
- **Data stored on the phone:** settings, best scores, Vs Computer progress, and counters that limit how often ads appear. These stay on the phone.
- **Data the developer collects:** no name, email, location or sign-in. Anonymous app usage events only where analytics is allowed.
- **Data collected by Google/partners (via AdMob and Firebase):** may include advertising ID, IP address, device and app information, ad interaction. Described in the privacy policy.
- **Children:** meant for people aged 13 and over.

## 9. Go Ad-Free (optional subscription)

- **What it is:** one subscription with two plans, **monthly** and **yearly**. Price in India: **₹49 per month** or **₹499 per year**. The app shows the price from Google Play in its own Go Ad-Free sheet, in the player's country and currency. Pages say "in India" and tell the reader that prices can differ in other countries.
- **What it removes:** all ads. No banner, native, full-screen or app-open ads, and no ad requests at all.
- **What it gives:** every Vs Computer level open early (section 4.4). Revive in Per Question 10s and +15 seconds in Minute Challenge are given at once, with no video to watch. The Training checkpoint has no ad.
- **If it ends:** Vs Computer levels the player completed stay open, the others lock again. Ads come back.
- **Where:** Settings & Info (Go Ad-Free) and the Vs Computer level screen.
- **Manage or cancel:** in the player's Google Play account. The Go Ad-Free sheet has a Manage subscription link.
- **Restore purchases:** in the Go Ad-Free sheet.
- **Free play is complete:** every mode and conversion works without paying. The subscription only removes ads and opens Vs Computer levels early.
- A subscription that ends or is refunded is noticed at the next app start. Offline, the last known answer is used for a limited time.

## 10. What the app does NOT do (so nobody claims it)

- No accounts, no login, no online leaderboards.
- No online multiplayer. Vs Friend is two players on one phone only. Vs Computer is one player against a bot.
- No cloud save. Scores and Vs Computer progress are stored on the phone and are lost if the app is deleted.
- No daily challenge, no streak across days.
- No one-time purchases and no other subscription.
- No iOS or web version.
- No languages other than English.
- No landscape mode.

## 11. Frequently needed answers (ready-made, copy to FAQ)

**What is Binary Practice?**
Binary Practice is a free Android game to practice converting numbers between binary, octal, decimal and hexadecimal.

**Is it free?**
Yes. It is free to download and play, and it shows ads through Google AdMob. An optional subscription called Go Ad-Free removes the ads. In India it costs ₹49 per month or ₹499 per year, and prices can differ in other countries.

**Is there a subscription?**
Only an optional one. Go Ad-Free is a monthly or yearly subscription that removes all ads and opens every Vs Computer level early. In India it costs ₹49 per month or ₹499 per year, and Google Play shows the exact price before you subscribe. The game itself is fully playable without it.

**What does Go Ad-Free do?**
It removes all ads, opens every Vs Computer level early, and gives revive and extra time at once without a video. You can manage or cancel it in your Google Play account, and restore it from the Go Ad-Free sheet.

**What happens if my Go Ad-Free subscription ends?**
Ads come back. Vs Computer levels you completed stay open, and the others lock again.

**Does it need internet?**
No for the games. Ads, the consent form and purchases need internet.

**Do I need an account?**
No. There are no accounts or sign-in.

**What game modes does it have?**
Single Player (Per Question 10s, Minute Challenge, Questions Challenge, No Rules), Training, and Multi Player (Vs Computer and Vs Friend).

**What is Vs Computer?**
A two-minute race against a bot on the same questions. Whoever solves more wins. You climb six levels: Grasshopper, Lizard, Octopus, Raccoon, Yellow Baboon and the special level GLORY.

**What is GLORY?**
The last Vs Computer level. It opens when you complete the other five. You choose the conversions and the number range, and the bot is the strongest.

**How do I unlock the Vs Computer levels?**
Complete a level by filling its 100-point bar, and the next one opens. GLORY opens when the first five are completed. Go Ad-Free opens all levels at once.

**What is Vs Friend?**
Two players on one phone, tug-of-war style. First to be 5 correct answers ahead wins.

**What is the difference between Training and the challenge modes?**
Training has no timer and saves no score. You choose the conversions, level and even a custom number range. The challenge modes are scored and save your best score.

**How many questions are in Questions Challenge?**
You choose 10, 20 or 50.

**What does "First attempt 8/10" mean?**
Eight of the ten questions were answered right on the first try.

**What happens in Per Question 10s if I type a wrong digit?**
The field turns red and the clock keeps running. Fix it with Backspace. The game ends only when a question runs out of time, and you may then be offered a video to continue once per game.

**What is the Training checkpoint?**
Every 35 questions the app shows your accuracy for the last block and the whole session. Tap "Watch ad to continue" to go on (plain "Continue" if no ad is available, or with Go Ad-Free).

**Do I have to watch ads to play?**
No. Rewarded videos (extra time, revive, Training continue) are the only ads you choose to watch. Banner, native and between-game ads appear unless you have Go Ad-Free.

**Does my progress sync between phones?**
No. Scores and Vs Computer progress are stored on the phone only, and are lost if you delete the app.

**Does it have multiplayer?**
Yes, local: Vs Friend is two players on one phone. There is no online multiplayer.

**Which themes are there?**
Hacker (green), Freeze (cyan) and Neon Mixtape (violet). Change it in Settings & Info.

**Is my data collected?**
The developer collects no name, email or account data. Ads and anonymous analytics follow your consent choice, and Google (AdMob, Firebase) may collect device information as described in the privacy policy.

**How do I contact the developer?**
Write to aimvnr.developers@gmail.com.

---

## 12. Version history (add one entry per release)

| Version | Date | Changes |
|---|---|---|
| 1.0.0 (build 2) | released | Initial release: Single Player (Per Question 10s, Minute Challenge, Questions Challenge, No Rules), Training, Multi Player (now called Vs Friend). |
| 1.0.0 (build 3) | released (before 1.1.0) | Tablet layout, portrait only, leading zeros, Questions Challenge stopwatch and First attempt x/total, Training checkpoint every 35 with "Watch ad to continue", ads reload when internet returns, screen stays on. These changes are in 1.1.0. |
| 1.1.0 (build 4) | 2026-11-28 | Vs Computer with six levels, three themes (Hacker, Freeze, Neon Mixtape), Go Ad-Free subscription, Multi Player choice screen (Vs Computer or Vs Friend), consent and analytics follow the player's choice, banners and native ads on the Multi Player choice and Vs Computer level screens. |

## 13. Coming in 1.2.0 (build 5): not live, do not copy to pages yet

Planned, may still change: links to the website and store page, Share Binary Practice, share score after a game, rate Binary Practice (in-app review prompt). Move this block into sections 3 to 11 on release day.

## 14. How to use this file

1. Before every release: update sections that changed, then the version history.
2. Copy sentences from sections 1 and 11 into the Play Store description, website home, FAQ and blog posts. Do not reword names (Per Question 10s, Minute Challenge, Questions Challenge, No Rules, Training, Multi Player, Vs Computer, Vs Friend, Go Ad-Free, Grasshopper, Lizard, Octopus, Raccoon, Yellow Baboon, GLORY, First attempt, Accuracy, Best streak).
3. Remove each CONFIRM marker only after checking it in the real app.