# Green code

This project is about protecting children. They will also live with the climate we leave them. So I tried not to waste energy, even in a small program.

## What I did

| Choice | Why it saves energy |
|---|---|
| 10,000 random draws, not 50,000 | The printed answer is the same, with less work |
| No work if nothing changed | `run.py` compares the files with the last run and stops |
| Charts written as SVG text | No plotting library to install or load |
| Only one library, numpy | A smaller download |
| Small icon files | All icons and charts together are about 32 KB |
| No server and no AI model | It runs on a normal laptop in about a tenth of a second |

## The formula

I used the Software Carbon Intensity standard, ISO/IEC 21031:2024.

$$SCI = \frac{(E \times I) + M}{R}$$

- $E$ is the energy used, in kWh
- $I$ is the carbon in one unit of electricity, in grams of CO2e for each kWh
- $M$ is a small part of the carbon from making the computer
- $R$ is the unit. Here it is one full calculation

## What I measured

I measured with [CodeCarbon](https://github.com/mlco2/codecarbon) 3.3.3, which has an MIT licence. Each version ran 200 times, because one run is too short to measure.

| | 50,000 draws, before | 10,000 draws, now |
|---|---|---|
| Time | 74 ms | 17 ms |
| Energy for one run | 0.000 000 239 kWh | 0.000 000 057 kWh |
| Carbon for one run | 0.31 mg CO2e | 0.07 mg CO2e |

**About 76% less carbon, and the printed numbers did not change.** A test in `tests/` checks the donut range at both sizes.

To be fair, both numbers are tiny. A million runs of the new version would cause about 73 grams. The habit matters more than the amount.

## What is estimated

- CodeCarbon could not read the power meter of the computer, so it guessed the power from the type of processor.
- For India it uses 670.13 g CO2e for each kWh. This is CodeCarbon's own number. I could not open the latest file from India's Central Electricity Authority to compare.
- It ran on a cloud computer that may not be in India.
- For $M$ I assumed 250 kg of CO2e for making a laptop that lasts four years. This is my assumption.
- Not counted: the energy used by artificial intelligence and by web searches while this was being made. I have no way to measure it. It is very likely much more than the code itself uses.

To measure again:

```
pip install codecarbon
python run.py --carbon
```
