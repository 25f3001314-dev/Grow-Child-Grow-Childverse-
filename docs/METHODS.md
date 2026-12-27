# How each number was calculated

The formulas are in the order of the entry. Under each one I say what every letter means. The code file is given so you can compare.

## 1. The donut: 13 things a child needs

Code: `childverse/needs.py`. Data: `data/needs.csv`, 35 indicators in 13 areas.

An indicator is the percent of children who face a gap. For example, 53 in 100 children cannot read a simple text at age 10.

### Step 1. One score for each area

Some areas have one indicator and some have six. So I first make one score for each area. I do this in three ways, because each way has a weakness.

**Formula 1, the mean**

$$a_d = \frac{1}{n_d}\sum_{i=1}^{n_d} p_{di}$$

**Formula 2, the median**: the middle value of the area.

**Formula 3, the logit mean**

$$c_d = \frac{1}{n_d}\sum_{i=1}^{n_d} \ln\frac{p_{di}}{1-p_{di}}, \qquad g_d = \frac{1}{1+e^{-c_d}}$$

- $d$ is the area, for example education
- $p_{di}$ is indicator number $i$ in area $d$, written between 0 and 1
- $n_d$ is the number of indicators in that area
- $c_d$ is the mean on the logit scale, and $g_d$ is that mean turned back into a proportion

Percents cannot go below 0 or above 100. The logit mean respects that. The simple mean does not.

### Step 2. Turn scores into shares of 100

**Formula 4**

$$S_d = \frac{100}{3}\sum_{k=1}^{3}\frac{m_{kd}}{\sum_{j=1}^{13} m_{kj}}$$

- $m_{kd}$ is the score of area $d$ from way $k$ (mean, median, logit mean)

**Worked example, digital safety.** Its three scores are 0.1447, 0.1500 and 0.1410. The totals of all 13 areas are 3.1573, 3.0200 and 2.9521. The shares are 4.58, 4.97 and 4.78. Their mean is **4.8**.

### Step 3. The range

**Formula 5**

$$s = \sqrt{\frac{\sum_d\sum_i (x_{di}-c_d)^2}{\sum_d (n_d-1)}}, \qquad c_d^{*} \sim N \left(c_d,\ \frac{s^2}{n_d}\right)$$

- $x_{di}$ is the indicator on the logit scale
- $s$ is the spread inside the areas. All areas share one spread, because an area with one indicator has no spread of its own
- $c_d^{*}$ is a new random centre for the area

I draw new centres 10,000 times, calculate the shares each time, and keep the middle 95 in 100 results. This gives **1 to 11** for digital safety.

I also tried random weights for the areas, and leaving out one area at a time. Random weights give a much wider range, 0 to 18. Leaving out one area gives 5.0 to 5.4. So the small share depends a lot on treating the 13 areas as equal.

## 2. What happens to children

Code: `childverse/harm.py`. All data are from UNICEF 2026.

**Formula 6**

$$r = 100 \times \frac{\text{children who faced this}}{\text{all children affected}}$$

Example: 14,869,241 / 20,318,881 = 0.7318, so **73 out of 100** were shown sexual content they did not want.

This is my ratio, not UNICEF's. One child can be in many groups, so the numbers do not add up to 100.

The number of children affected, 20,318,881, is the plain sum of the 21 countries.

## 3. Who does it: the pie

57, 27 and 16 are the numbers printed by UNICEF. They add up to 100, so a pie is correct here. Nothing was calculated.

## 4. Why children stay trapped

Code: `childverse/harm.py`

**Formula 7, the mean of countries**

$$\bar{r} = \frac{1}{C}\sum_{c=1}^{C} r_c$$

- $r_c$ is the result in country $c$, and $C$ is the number of countries, 21 for most reasons and 9 for "first met online"

Every country counts the same, so one large country does not decide the result.

**Formula 8, reasons for silence**

$$r_c = \frac{t_c \times q_c}{100}$$

- $t_c$ is how many out of 100 told no one
- $q_c$ is how many of those silent children gave this reason, out of 100

UNICEF asked the reason only to children who told no one. The formula brings it back to all children affected. If 40 out of 100 were silent and 25 out of 100 of them felt shame, shame is 40 × 25 / 100 = 10.

**Formula 9, the range.** I pick 21 countries at random from the 21, and a country can be picked twice. I take the mean, repeat this 10,000 times, and keep the middle 95 in 100. This is called a bootstrap (Efron, 1979). These are ranges for the choice of countries only.

## 5. Which app

Code: `childverse/apps.py`. Data: `data/apps.csv`, `data/uk_population.csv`.

A count alone is not fair. An app with more users will have more cases. So I measured it in three ways.

**Way 1, count the cases.** Out of 100 cases in 21 countries, how many named this app. UNICEF, Table A14.

**Way 2, divide by users**

**Formula 10**

$$U_a = N_{7\text{-}17} \times k_a + N_{18\text{-}21} \times y_a$$

**Formula 11**

$$R_a = \frac{X_a}{U_a}$$

**Formula 12**

$$v_a = 100 \times \frac{R_a}{\sum_b R_b}$$

- $U_a$ is the number of users of app $a$ aged 7 to 21 in the UK
- $N$ is the number of people of that age
- $k_a$ and $y_a$ are the shares of children and of young adults who use the app
- $X_a$ is the number of police recorded image crimes that named the app in 2023/24
- $R_a$ is crimes for each million users, and $v_a$ is the share out of 100

**Worked example, Snapchat.** There are 9,135,768 people aged 7 to 17 and 3,265,235 aged 18 to 21. Users = 9.1358 × 0.50 + 3.2652 × 0.78 = 7.115 million. Rate = 3,648 / 7.115 = 512.7. The six rates add up to 855.7. So 100 × 512.7 / 855.7 = 59.9, printed as **60**.

This is the same idea as an age-specific rate in public health, events divided by people of that age.

**Way 3, ask the children.** Out of 100 users of the app aged 9 to 17, how many had a sexual contact there. Thorn, Figure 8.

**The joined score**

**Formula 13**

$$J_a = \sqrt[3]{A_a \times B_a \times C_a}$$

**Formula 14**

$$\text{score}_a = 100 \times \frac{J_a}{\sum_b J_b}$$

- $A_a$, $B_a$ and $C_a$ are the three ways, each first made to add up to 100

This is a geometric mean. The UN uses the same kind of mean in the Human Development Index. An app gets a high score only when it is high in most of the ways.

**Rounding.** Six rounded numbers may add up to 98 or 101. I use the largest remainder method, so that they add up to 100.

**Checks.** Snapchat is first in 60 or more out of 100 in way 2 for all age groups I tried. But if I remove way 2, Facebook is first with 27 and Snapchat has 15. So the order depends on the police data.

| Joined score | Snapchat | Facebook | Instagram | WhatsApp | TikTok | YouTube |
|---|---|---|---|---|---|---|
| Printed in the entry | 27 | 23 | 19 | 16 | 8 | 7 |
| Simple mean in place of cube root | 31 | 22 | 17 | 16 | 8 | 6 |
| Without way 1 | 41 | 16 | 18 | 12 | 7 | 6 |
| Without way 2 | 15 | 27 | 19 | 21 | 11 | 7 |
| Without way 3 | 29 | 25 | 19 | 14 | 7 | 6 |

## 6. Link with distress (not used in the entry)

Code: `childverse/distress.py`. I did this early in the project and kept it here so the record is complete.

**Formula 15, Levin's formula**

$$L = \frac{P(RR-1)}{1+P(RR-1)}$$

- $P$ is the proportion of children affected
- $RR$ is how many times more common the distress is among them

**Formula 16, average over countries (DerSimonian and Laird, 1986)**

$$\hat\theta = \frac{\sum w_c \ln RR_c}{\sum w_c}, \qquad w_c = \frac{1}{SE_c^2+\tau^2}, \qquad I^2 = \max\left(0,\ 1-\frac{C-1}{Q}\right)$$

- $SE_c$ is the standard error, from the published 95% range: $\ln(\text{high}/\text{low}) / 3.92$
- $\tau^2$ is the real difference between countries
- $Q = \sum (\ln RR_c - \bar\theta)^2 / SE_c^2$, where $\bar\theta$ is the average with $\tau^2 = 0$

Suicidal thoughts were 3.8 times and self-harm 4.5 times as common among affected children. The countries differ a lot ($I^2$ = 91 and 84). This is a link. It does not prove that one caused the other, so I left it out of the entry.

## 7. Paper tests of the design

Code: `childverse/safety.py`

**Test A.** The system has 14 parts. I broke every group of one, two and three parts.

$$\binom{14}{1}+\binom{14}{2}+\binom{14}{3} = 14 + 91 + 364 = 469$$

Help stopped in none of them. With four broken parts there are 1,001 groups, and help stopped in 9.

**Test B.** I joined 5 kinds of person, 5 lures, 5 pressures, 6 requests and 3 places: 5 × 5 × 5 × 6 × 3 = 2,250 invented approaches. "Avoid strangers" missed 1,800. "Judge the request and the silence" missed 75, and all 75 are friendly talk with no request and no pressure.

This is counting, not an experiment. It shows a hole in a rule. It does not show that children become safer.

## 8. Money

Code: `childverse/money.py`. Data: `data/cost.csv`, `data/pilot.csv`.

- Low cost: 3.00 + 2.00 + 1.10 + 1.50 + 0.80 + 0.70 = **$9.10**
- High cost: 9.10 − 2.00 + 13.50 = **$20.60**
- Home visits: 4 visits × 50 rupees / 2 children / 92.5 rupees = $1.08, printed as $1.10
- One cent from each advert dollar: 11 billion × 0.01 = **$110 million**
- Times the need of 1 million children: 110 / 20.6 = **5.3**
- Trial: the sum of `pilot.csv` × 1.15 = **$230,152**, printed as $230,000

## 9. Growth of reports

1,400,000 / 44,155 = **31.7**, printed as 32 times.

## References for the methods

- Levin ML (1953). The occurrence of lung cancer in man.
- Efron B (1979). Bootstrap methods: another look at the jackknife.
- DerSimonian R, Laird N (1986). Meta-analysis in clinical trials.
- UNDP. Human Development Report, technical notes.
