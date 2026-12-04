# Alarm rules (theta = 30; objective = false alarms + 0.1 re-alarms + 10 x late)

## CMAPSS-FD001

| model                         | family                               | rule        | params                 |   false_alarms |   missed |   late |   realarms |    lead |   objective |
|:------------------------------|:-------------------------------------|:------------|:-----------------------|---------------:|---------:|-------:|-----------:|--------:|------------:|
| Timestral-5M+cov@pit          | zero-shot                            | median+k3   |                        |          0.07  |    0     |  0     |      0     |  33.64  |       0.07  |
| Timestral-5M+ew10@pit         | zero-shot                            | median+k3   |                        |          0.08  |    0     |  0     |      0     |  35.24  |       0.08  |
| Timestral-5M+ew10@pit         | zero-shot                            | quantile*   | {"q": 0.4, "k": 3}     |          0.08  |    0     |  0     |      0     |  35.6   |       0.08  |
| Timestral-5M@pit              | zero-shot                            | quantile*   | {"q": 0.4, "k": 3}     |          0.07  |    0     |  0.002 |      0     |  33.96  |       0.09  |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+k3   |                        |          0.12  |    0     |  0     |      0     |  36.72  |       0.12  |
| Timestral-5M+ew10@pit         | zero-shot                            | median+hyst |                        |          0.16  |    0     |  0     |      0     |  39.04  |       0.16  |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+hyst |                        |          0.17  |    0     |  0     |      0.01  |  39.08  |       0.171 |
| Timestral-5M@thr              | zero-shot                            | median+k3   |                        |          0.18  |    0     |  0     |      0     |  38.64  |       0.18  |
| drift30+ew10@thr+pit          | zero-shot                            | median+k3   |                        |          0.18  |    0     |  0     |      0.01  |  38.76  |       0.181 |
| drift30@thr                   | zero-shot                            | median+k3   |                        |          0.19  |    0     |  0     |      0.01  |  38.8   |       0.191 |
| Timestral-5M+cov@pit          | zero-shot                            | median+hyst |                        |          0.21  |    0     |  0     |      0.03  |  40.48  |       0.213 |
| Timestral-5M+cov@thr          | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.18  |    0     |  0.004 |      0     |  37.88  |       0.22  |
| Timestral-5M+cov@thr          | zero-shot                            | median+k3   |                        |          0.22  |    0     |  0     |      0     |  40.36  |       0.22  |
| drift30+ew10@thr+pit          | zero-shot                            | median+hyst |                        |          0.22  |    0     |  0     |      0.01  |  40.76  |       0.221 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median      |                        |          0.21  |    0     |  0     |      0.13  |  36.92  |       0.223 |
| Timestral-5M@thr              | zero-shot                            | median+hyst |                        |          0.23  |    0     |  0     |      0     |  43     |       0.23  |
| drift30+ew10@thr+pit          | zero-shot                            | median      |                        |          0.23  |    0     |  0     |      0.02  |  40.76  |       0.232 |
| drift30@thr                   | zero-shot                            | median+hyst |                        |          0.23  |    0     |  0     |      0.02  |  41.28  |       0.232 |
| Timestral-5M@thr+pit          | zero-shot                            | median+k3   |                        |          0.24  |    0     |  0     |      0     |  42.08  |       0.24  |
| drift30@thr+pit               | zero-shot                            | median+k3   |                        |          0.24  |    0     |  0     |      0.01  |  40.8   |       0.241 |
| Timestral-5M+cov@thr          | zero-shot                            | median+hyst |                        |          0.25  |    0     |  0     |      0     |  44.28  |       0.25  |
| Timestral-5M+ew10@pit         | zero-shot                            | median      |                        |          0.23  |    0     |  0     |      0.24  |  33.4   |       0.254 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+hyst |                        |          0.26  |    0     |  0     |      0     |  44.12  |       0.26  |
| drift30@thr+pit               | zero-shot                            | median+hyst |                        |          0.26  |    0     |  0     |      0.01  |  43.04  |       0.261 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+k3   |                        |          0.27  |    0     |  0     |      0     |  44.8   |       0.27  |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+k3   |                        |          0.27  |    0     |  0     |      0     |  44.52  |       0.27  |
| drift30@thr                   | zero-shot                            | median      |                        |          0.27  |    0     |  0     |      0.07  |  40.4   |       0.277 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+k3   |                        |          0.28  |    0     |  0     |      0     |  47.24  |       0.28  |
| Timestral-5M+ew10@thr         | zero-shot                            | median+hyst |                        |          0.28  |    0     |  0     |      0     |  46.92  |       0.28  |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+hyst |                        |          0.28  |    0     |  0     |      0.01  |  47.48  |       0.281 |
| Timestral-5M@thr+pit          | zero-shot                            | median+hyst |                        |          0.29  |    0     |  0     |      0.01  |  45.24  |       0.291 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.027 |    0.027 |  0.027 |      0.01  |  30.304 |       0.301 |
| drift30@thr+pit               | zero-shot                            | median      |                        |          0.3   |    0     |  0     |      0.08  |  42.64  |       0.308 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+hyst |                        |          0.32  |    0     |  0     |      0.01  |  50.08  |       0.321 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+hyst |                        |          0.33  |    0     |  0     |      0.03  |  47.8   |       0.333 |
| Timestral-5M@pit              | zero-shot                            | median+hyst |                        |          0.33  |    0     |  0     |      0.12  |  39.92  |       0.342 |
| DAST                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.026 |    0.032 |  0.032 |      0.006 |  31.083 |       0.347 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median      |                        |          0.37  |    0     |  0     |      0.11  |  46.8   |       0.381 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median      |                        |          0.38  |    0     |  0     |      0.19  |  41.96  |       0.399 |
| Timestral-5M+ew10@thr         | zero-shot                            | median      |                        |          0.39  |    0     |  0     |      0.13  |  45.44  |       0.403 |
| Timestral-5M@thr              | zero-shot                            | median      |                        |          0.39  |    0     |  0     |      0.25  |  39.76  |       0.415 |
| Timestral-5M+cov@thr          | zero-shot                            | median      |                        |          0.4   |    0     |  0     |      0.23  |  41.6   |       0.423 |
| Timestral-5M@thr+pit          | zero-shot                            | median      |                        |          0.41  |    0     |  0     |      0.18  |  43.36  |       0.428 |
| DAST                          | supervised (5 seeds)                 | median      | per seed               |          0.034 |    0.04  |  0.04  |      0.136 |  28.836 |       0.448 |
| Timestral-5M+cov@pit          | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.06  |    0.04  |  0.04  |      0     |  32.333 |       0.46  |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median      |                        |          0.45  |    0     |  0     |      0.16  |  48.12  |       0.466 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | risk*       | {"p_on": 0.55, "k": 5} |          0.05  |    0.04  |  0.042 |      0     |  33.542 |       0.47  |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.07  |    0.04  |  0.04  |      0     |  34.583 |       0.47  |
| Timestral-5M+ew10@pit         | zero-shot                            | risk*       | {"p_on": 0.35, "k": 5} |          0.05  |    0.04  |  0.042 |      0     |  34.125 |       0.47  |
| Timestral-5M@pit              | zero-shot                            | median+k3   |                        |          0.06  |    0.04  |  0.042 |      0     |  32.583 |       0.48  |
| Timestral-5M+cov@pit          | zero-shot                            | risk*       | {"p_on": 0.3, "k": 5}  |          0.09  |    0.04  |  0.04  |      0     |  33.667 |       0.49  |
| TSMixer                       | supervised (5 seeds)                 | median+hyst | per seed               |          0.032 |    0.048 |  0.048 |      0.008 |  31.112 |       0.513 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median      |                        |          0.52  |    0     |  0     |      0.3   |  45.8   |       0.55  |
| drift30@thr                   | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.12  |    0.04  |  0.044 |      0     |  36.292 |       0.56  |
| drift30+ew10@thr              | zero-shot                            | median+hyst |                        |          0.16  |    0.04  |  0.04  |      0     |  38.875 |       0.56  |
| drift30+ew10@thr              | zero-shot                            | median      |                        |          0.16  |    0.04  |  0.04  |      0     |  38.875 |       0.56  |
| Timestral-5M+ew10@thr         | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.19  |    0.04  |  0.04  |      0     |  39.375 |       0.59  |
| Timestral-5M+ew10@thr         | zero-shot                            | risk*       | {"p_on": 0.65, "k": 5} |          0.19  |    0.04  |  0.04  |      0     |  39     |       0.59  |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.19  |    0.04  |  0.04  |      0     |  38.042 |       0.59  |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | risk*       | {"p_on": 0.6, "k": 5}  |          0.19  |    0.04  |  0.04  |      0     |  38.167 |       0.59  |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+k3   |                        |          0.2   |    0.04  |  0.04  |      0     |  40.542 |       0.6   |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | risk*       | {"p_on": 0.5, "k": 5}  |          0.2   |    0.04  |  0.04  |      0     |  38.958 |       0.6   |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.2   |    0.04  |  0.04  |      0     |  38.542 |       0.6   |
| Timestral-5M+ew10@thr         | zero-shot                            | median+k3   |                        |          0.25  |    0.04  |  0.04  |      0     |  44.75  |       0.65  |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.03  |    0.067 |  0.067 |      0     |  30.477 |       0.697 |
| naive@thr+pit                 | zero-shot                            | median+hyst |                        |          0.71  |    0     |  0.002 |      0.37  |  49.24  |       0.767 |
| Timestral-5M+cov@pit          | zero-shot                            | median      |                        |          0.34  |    0.04  |  0.042 |      0.48  |  31.708 |       0.808 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.033 |    0.08  |  0.08  |      0.01  |  32.147 |       0.834 |
| Timestral-5M@pit              | zero-shot                            | risk*       | {"p_on": 0.65, "k": 2} |          0.05  |    0.08  |  0.08  |      0.02  |  31.304 |       0.852 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.027 |    0.08  |  0.083 |      0     |  29.675 |       0.86  |
| Timestral-5M@thr              | zero-shot                            | quantile*   | {"q": 0.7, "k": 3}     |          0.1   |    0.08  |  0.08  |      0     |  36     |       0.9   |
| TCN                           | supervised (5 seeds)                 | median+hyst | per seed               |          0.032 |    0.088 |  0.088 |      0.03  |  28.333 |       0.915 |
| Timestral-5M@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.08  |    0.08  |  0.084 |      0     |  33.696 |       0.92  |
| Timestral-5M@thr              | zero-shot                            | risk*       | {"p_on": 0.65, "k": 5} |          0.09  |    0.08  |  0.084 |      0     |  35.217 |       0.93  |
| drift30@thr+pit               | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.08  |    0.08  |  0.086 |      0     |  34.826 |       0.94  |
| Timestral-5M@thr+pit          | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.08  |    0.08  |  0.086 |      0     |  33.348 |       0.94  |
| drift30@thr+pit               | zero-shot                            | risk*       | {"p_on": 0.6, "k": 5}  |          0.08  |    0.08  |  0.086 |      0     |  35.609 |       0.94  |
| Timestral-5M@pit              | zero-shot                            | median      |                        |          0.46  |    0.04  |  0.042 |      0.64  |  31.042 |       0.944 |
| drift30+ew10@thr              | zero-shot                            | median+k3   |                        |          0.12  |    0.08  |  0.084 |      0     |  37.348 |       0.96  |
| TSMixer                       | supervised (5 seeds)                 | median      | per seed               |          0.038 |    0.096 |  0.1   |      0.206 |  27.645 |       1.059 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.05  |    0.107 |  0.107 |      0.007 |  31.14  |       1.124 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.023 |    0.12  |  0.123 |      0.003 |  29.64  |       1.25  |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.023 |    0.12  |  0.123 |      0.003 |  29.271 |       1.25  |
| drift30@thr                   | zero-shot                            | risk*       | {"p_on": 0.85, "k": 5} |          0.06  |    0.12  |  0.122 |      0     |  34.227 |       1.28  |
| Timestral-5M+cov              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.06  |    0.12  |  0.126 |      0.03  |  31.318 |       1.323 |
| Timestral-5M+cov@thr          | zero-shot                            | risk*       | {"p_on": 0.85, "k": 2} |          0.07  |    0.12  |  0.126 |      0     |  33.136 |       1.33  |
| drift30+ew10@thr+pit          | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.07  |    0.12  |  0.126 |      0     |  34.818 |       1.33  |
| drift30+ew10@thr              | zero-shot                            | risk*       | {"p_on": 0.8, "k": 5}  |          0.08  |    0.12  |  0.126 |      0     |  35.591 |       1.34  |
| drift30+ew10@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.6, "k": 5}  |          0.08  |    0.12  |  0.126 |      0     |  35.455 |       1.34  |
| Timestral-5M+cov@thr+pit      | zero-shot                            | risk*       | {"p_on": 0.75, "k": 1} |          0.06  |    0.12  |  0.128 |      0     |  32.273 |       1.34  |
| drift30+ew10@thr              | zero-shot                            | quantile*   | {"q": 0.7, "k": 5}     |          0.08  |    0.12  |  0.126 |      0     |  35.545 |       1.34  |
| Timestral-5M+cov@thr+pit      | zero-shot                            | quantile*   | {"q": 0.7, "k": 3}     |          0.07  |    0.12  |  0.128 |      0     |  33.5   |       1.35  |
| Timestral-5M                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.03  |    0.12  |  0.132 |      0.01  |  29     |       1.351 |
| TSMixer                       | supervised (5 seeds)                 | median+k3   | per seed               |          0.014 |    0.128 |  0.136 |      0.004 |  27.106 |       1.37  |
| naive@thr+pit                 | zero-shot                            | median+k3   |                        |          0.19  |    0.12  |  0.12  |      0     |  46.045 |       1.39  |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.13  |    0.12  |  0.126 |      0.01  |  36.955 |       1.391 |
| Timestral-5M+ew10             | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.02  |    0.12  |  0.138 |      0.01  |  27.864 |       1.401 |
| TCN                           | supervised (5 seeds)                 | median      | per seed               |          0.048 |    0.136 |  0.14  |      0.294 |  24.846 |       1.473 |
| naive@thr+pit                 | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.18  |    0.12  |  0.13  |      0     |  41.136 |       1.48  |
| naive@thr+pit                 | zero-shot                            | risk*       | {"p_on": 0.5, "k": 5}  |          0.18  |    0.12  |  0.13  |      0     |  41.227 |       1.48  |
| naive@thr                     | zero-shot                            | median+hyst |                        |          0.17  |    0.12  |  0.13  |      0.12  |  33.545 |       1.482 |
| naive@pit                     | zero-shot                            | median+hyst |                        |          0.13  |    0.12  |  0.14  |      0.04  |  35.773 |       1.534 |
| DAST                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.01  |    0.16  |  0.162 |      0     |  28.076 |       1.626 |
| LSTM                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.016 |    0.16  |  0.164 |      0.006 |  27.638 |       1.653 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.03  |    0.16  |  0.164 |      0.007 |  29.389 |       1.671 |
| Timestral-5M+cov+ew10         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.04  |    0.16  |  0.168 |      0.01  |  29.238 |       1.721 |
| HistGB                        | supervised (5 seeds)                 | median+hyst | per seed               |          0.024 |    0.168 |  0.171 |      0.042 |  26.908 |       1.74  |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | risk*       | {"p_on": 0.75, "k": 2} |          0.07  |    0.16  |  0.174 |      0     |  33.381 |       1.81  |
| LSTM                          | supervised (5 seeds)                 | median      | per seed               |          0.018 |    0.176 |  0.18  |      0.03  |  26.925 |       1.817 |
| Transformer                   | supervised (5 seeds)                 | median+hyst | per seed               |          0.018 |    0.168 |  0.18  |      0.006 |  26.365 |       1.819 |
| naive                         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.07  |    0.16  |  0.184 |      0     |  34.571 |       1.91  |
| naive@pit                     | zero-shot                            | quantile*   | {"q": 0.4, "k": 2}     |          0.08  |    0.16  |  0.184 |      0.01  |  33.905 |       1.921 |
| naive@thr+pit                 | zero-shot                            | median      |                        |          1.46  |    0.04  |  0.042 |      1.29  |  41.458 |       2.009 |
| CATT+TCT                      | supervised (5 seeds)                 | median+hyst | per seed               |          0.02  |    0.2   |  0.202 |      0.004 |  27.409 |       2.044 |
| CATT+TCT                      | supervised (5 seeds)                 | median      | per seed               |          0.02  |    0.208 |  0.211 |      0.036 |  26.823 |       2.132 |
| LSTM                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.014 |    0.2   |  0.212 |      0.002 |  25.306 |       2.138 |
| Transformer                   | supervised (5 seeds)                 | median      | per seed               |          0.018 |    0.2   |  0.214 |      0.06  |  25.203 |       2.164 |
| naive@thr                     | zero-shot                            | median      |                        |          0.33  |    0.16  |  0.186 |      0.55  |  28.762 |       2.245 |
| Timestral-5M                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.02  |    0.2   |  0.228 |      0     |  26.6   |       2.3   |
| naive@pit                     | zero-shot                            | median      |                        |          0.32  |    0.16  |  0.196 |      0.58  |  28.333 |       2.338 |
| naive@pit                     | zero-shot                            | risk*       | {"p_on": 0.4, "k": 3}  |          0.07  |    0.2   |  0.234 |      0     |  33.1   |       2.41  |
| naive@thr                     | zero-shot                            | median+k3   |                        |          0.03  |    0.2   |  0.238 |      0.01  |  28.8   |       2.411 |
| naive@pit                     | zero-shot                            | median+k3   |                        |          0.06  |    0.2   |  0.24  |      0     |  29.7   |       2.46  |
| TCN                           | supervised (5 seeds)                 | median+k3   | per seed               |          0.012 |    0.24  |  0.248 |      0.004 |  23.612 |       2.496 |
| HistGB                        | supervised (5 seeds)                 | median      | per seed               |          0.03  |    0.24  |  0.251 |      0.182 |  24.441 |       2.56  |
| drift30@pit                   | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0     |    0.24  |  0.262 |      0.01  |  26.684 |       2.621 |
| drift30@pit                   | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.24  |  0.264 |      0     |  26.421 |       2.64  |
| drift30@pit                   | zero-shot                            | median+hyst |                        |          0     |    0.24  |  0.264 |      0     |  26.421 |       2.64  |
| drift30@pit                   | zero-shot                            | median      |                        |          0     |    0.24  |  0.264 |      0.02  |  26     |       2.642 |
| naive@thr                     | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.04  |    0.24  |  0.274 |      0     |  28.789 |       2.78  |
| naive@thr                     | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.05  |    0.24  |  0.274 |      0.02  |  28.368 |       2.792 |
| Transformer                   | supervised (5 seeds)                 | median+k3   | per seed               |          0.008 |    0.264 |  0.288 |      0.002 |  24.102 |       2.884 |
| CATT+TCT                      | supervised (5 seeds)                 | median+k3   | per seed               |          0.012 |    0.288 |  0.297 |      0     |  25.452 |       2.98  |
| Timestral-5M+cov              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.03  |    0.28  |  0.306 |      0.01  |  28.222 |       3.091 |
| drift30@pit                   | zero-shot                            | median+k3   |                        |          0     |    0.28  |  0.322 |      0     |  23.833 |       3.22  |
| HistGB                        | supervised (5 seeds)                 | median+k3   | per seed               |          0.01  |    0.328 |  0.346 |      0.002 |  23.128 |       3.466 |
| Timestral-5M+cov+ew10         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.32  |  0.362 |      0.01  |  24.412 |       3.621 |
| Ridge                         | supervised (5 seeds)                 | median+hyst | per seed               |          0     |    0.36  |  0.372 |      0     |  24.312 |       3.72  |
| drift30                       | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0     |    0.36  |  0.402 |      0     |  23.188 |       4.02  |
| Timestral-5M+cov              | zero-shot                            | median+hyst |                        |          0     |    0.4   |  0.456 |      0.01  |  22.267 |       4.561 |
| Ridge                         | supervised (5 seeds)                 | median      | per seed               |          0     |    0.44  |  0.464 |      0.05  |  22.5   |       4.645 |
| Timestral-5M+ew10             | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.44  |  0.484 |      0     |  22.857 |       4.84  |
| Timestral-5M+cov              | zero-shot                            | median      |                        |          0     |    0.44  |  0.504 |      0.03  |  21.071 |       5.043 |
| Timestral-5M                  | zero-shot                            | median+hyst |                        |          0     |    0.48  |  0.524 |      0.01  |  22.077 |       5.241 |
| Timestral-5M                  | zero-shot                            | median      |                        |          0     |    0.48  |  0.546 |      0.05  |  20.692 |       5.465 |
| drift30+ew10@pit              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0     |    0.52  |  0.574 |      0     |  21.5   |       5.74  |
| drift30+ew10@pit              | zero-shot                            | median      |                        |          0     |    0.52  |  0.576 |      0     |  21     |       5.76  |
| drift30+ew10@pit              | zero-shot                            | median+hyst |                        |          0     |    0.52  |  0.576 |      0     |  21     |       5.76  |
| drift30+ew10@pit              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.52  |  0.576 |      0     |  21     |       5.76  |
| drift30                       | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.52  |  0.578 |      0     |  20.417 |       5.78  |
| hi-direct                     | zero-shot                            | median+hyst |                        |          0     |    0.52  |  0.58  |      0     |  19.167 |       5.8   |
| Timestral-5M+ew10             | zero-shot                            | median+hyst |                        |          0     |    0.52  |  0.582 |      0     |  20.25  |       5.82  |
| Timestral-5M+cov+ew10         | zero-shot                            | median+hyst |                        |          0     |    0.52  |  0.582 |      0     |  20.667 |       5.82  |
| Timestral-5M+cov+ew10         | zero-shot                            | median      |                        |          0     |    0.52  |  0.586 |      0.01  |  20.5   |       5.861 |
| Timestral-5M+ew10             | zero-shot                            | median      |                        |          0     |    0.52  |  0.59  |      0.02  |  19.75  |       5.902 |
| drift30+ew10                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0     |    0.56  |  0.598 |      0     |  21.273 |       5.98  |
| drift30                       | zero-shot                            | median+hyst |                        |          0     |    0.56  |  0.608 |      0     |  19.727 |       6.08  |
| drift30+ew10                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.56  |  0.61  |      0     |  20.182 |       6.1   |
| drift30                       | zero-shot                            | median      |                        |          0     |    0.56  |  0.614 |      0.01  |  19.364 |       6.141 |
| Ridge                         | supervised (5 seeds)                 | median+k3   | per seed               |          0     |    0.6   |  0.618 |      0     |  22.4   |       6.18  |
| Timestral-5M+cov+ew10         | zero-shot                            | median+k3   |                        |          0     |    0.56  |  0.626 |      0     |  19.545 |       6.26  |
| Timestral-5M+ew10             | zero-shot                            | median+k3   |                        |          0     |    0.56  |  0.634 |      0     |  18.727 |       6.34  |
| Timestral-5M                  | zero-shot                            | median+k3   |                        |          0     |    0.56  |  0.636 |      0     |  18.727 |       6.36  |
| Timestral-5M+cov              | zero-shot                            | median+k3   |                        |          0     |    0.56  |  0.642 |      0     |  18.727 |       6.42  |
| drift30+ew10@pit              | zero-shot                            | median+k3   |                        |          0     |    0.6   |  0.644 |      0     |  20.5   |       6.44  |
| drift30+ew10                  | zero-shot                            | median      |                        |          0     |    0.6   |  0.648 |      0     |  19.9   |       6.48  |
| drift30+ew10                  | zero-shot                            | median+hyst |                        |          0     |    0.6   |  0.648 |      0     |  19.9   |       6.48  |
| drift30                       | zero-shot                            | median+k3   |                        |          0     |    0.6   |  0.668 |      0     |  17.7   |       6.68  |
| drift30+ew10                  | zero-shot                            | median+k3   |                        |          0     |    0.64  |  0.682 |      0     |  19.111 |       6.82  |
| naive                         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.68  |  0.738 |      0.01  |  16.5   |       7.381 |
| hi-direct                     | zero-shot                            | median      |                        |          0     |    0.64  |  0.742 |      0.09  |  14.444 |       7.429 |
| hi-direct                     | zero-shot                            | median+k3   |                        |          0     |    0.76  |  0.838 |      0     |  13.5   |       8.38  |
| naive                         | zero-shot                            | median+hyst |                        |          0     |    0.96  |  0.978 |      0     |  11     |       9.78  |
| naive                         | zero-shot                            | median      |                        |          0     |    1     |  1     |      0     | nan     |      10     |
| naive                         | zero-shot                            | median+k3   |                        |          0     |    1     |  1     |      0     | nan     |      10     |

## CMAPSS-FD002

| model                         | family                               | rule        | params                 |   false_alarms |   missed |   late |   realarms |   lead |   objective |
|:------------------------------|:-------------------------------------|:------------|:-----------------------|---------------:|---------:|-------:|-----------:|-------:|------------:|
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+k3   |                        |          0.12  |    0     |  0     |      0     | 36.467 |       0.12  |
| Timestral-5M+cov@pit          | zero-shot                            | median+k3   |                        |          0.089 |    0     |  0.003 |      0.012 | 33.35  |       0.123 |
| Timestral-5M+cov@thr          | zero-shot                            | median+k3   |                        |          0.189 |    0     |  0     |      0.004 | 41.617 |       0.19  |
| Timestral-5M@thr              | zero-shot                            | median+k3   |                        |          0.189 |    0     |  0     |      0.004 | 42.483 |       0.19  |
| Timestral-5M+ew10@pit         | zero-shot                            | median+hyst |                        |          0.189 |    0     |  0     |      0.031 | 37.117 |       0.192 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.054 |    0.011 |  0.015 |      0.019 | 29.763 |       0.203 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.055 |    0.011 |  0.015 |      0.019 | 30.168 |       0.204 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+hyst |                        |          0.208 |    0     |  0     |      0.015 | 40.9   |       0.21  |
| drift30@thr+pit               | zero-shot                            | median+k3   |                        |          0.22  |    0     |  0     |      0.015 | 42.2   |       0.222 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+k3   |                        |          0.224 |    0     |  0     |      0     | 45.433 |       0.224 |
| TSMixer                       | supervised (5 seeds)                 | median+hyst | per seed               |          0.066 |    0.013 |  0.016 |      0.033 | 30.138 |       0.231 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+k3   |                        |          0.243 |    0     |  0     |      0.004 | 46.633 |       0.244 |
| Timestral-5M@thr+pit          | zero-shot                            | median+k3   |                        |          0.255 |    0     |  0     |      0     | 47.35  |       0.255 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.076 |    0.017 |  0.018 |      0.015 | 32.299 |       0.255 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.073 |    0.011 |  0.019 |      0.028 | 30.369 |       0.262 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.048 |    0.017 |  0.022 |      0.005 | 30.062 |       0.265 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+hyst |                        |          0.27  |    0     |  0     |      0.008 | 48.267 |       0.271 |
| Timestral-5M+ew10@pit         | zero-shot                            | median+k3   |                        |          0.062 |    0.017 |  0.022 |      0.004 | 32.864 |       0.279 |
| Timestral-5M+cov@pit          | zero-shot                            | risk*       | {"p_on": 0.4, "k": 5}  |          0.089 |    0.017 |  0.019 |      0     | 34.017 |       0.28  |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+k3   |                        |          0.282 |    0     |  0     |      0.004 | 48.383 |       0.282 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.066 |    0.017 |  0.022 |      0     | 32.78  |       0.282 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | risk*       | {"p_on": 0.55, "k": 5} |          0.058 |    0.017 |  0.023 |      0     | 32     |       0.283 |
| Timestral-5M@thr              | zero-shot                            | median+hyst |                        |          0.286 |    0     |  0     |      0.019 | 46.55  |       0.288 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+k3   |                        |          0.29  |    0     |  0     |      0     | 50.483 |       0.29  |
| Timestral-5M+cov@thr          | zero-shot                            | median+hyst |                        |          0.29  |    0     |  0     |      0.031 | 45.65  |       0.293 |
| Timestral-5M+cov@pit          | zero-shot                            | median+hyst |                        |          0.29  |    0     |  0     |      0.116 | 38.65  |       0.301 |
| drift30@thr+pit               | zero-shot                            | median+hyst |                        |          0.297 |    0     |  0     |      0.042 | 45.217 |       0.302 |
| Timestral-5M+cov@pit          | zero-shot                            | quantile*   | {"q": 0.4, "k": 5}     |          0.077 |    0.017 |  0.023 |      0     | 33.305 |       0.302 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+k3   |                        |          0.309 |    0     |  0     |      0.004 | 51.4   |       0.309 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+hyst |                        |          0.309 |    0     |  0     |      0.015 | 49.633 |       0.31  |
| Timestral-5M@pit              | zero-shot                            | median+k3   |                        |          0.081 |    0.017 |  0.024 |      0.023 | 30.966 |       0.325 |
| Timestral-5M@thr+pit          | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.135 |    0.017 |  0.019 |      0     | 37.627 |       0.327 |
| Timestral-5M@pit              | zero-shot                            | quantile*   | {"q": 0.4, "k": 5}     |          0.069 |    0.017 |  0.026 |      0     | 32.136 |       0.328 |
| LSTM                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.029 |    0.017 |  0.03  |      0.008 | 27.119 |       0.334 |
| Timestral-5M@pit              | zero-shot                            | risk*       | {"p_on": 0.4, "k": 5}  |          0.077 |    0.017 |  0.026 |      0.004 | 33.186 |       0.336 |
| drift30@thr                   | zero-shot                            | median+k3   |                        |          0.17  |    0.017 |  0.017 |      0.015 | 38.661 |       0.338 |
| Timestral-5M@pit              | zero-shot                            | median+hyst |                        |          0.328 |    0     |  0     |      0.158 | 36.1   |       0.344 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+hyst |                        |          0.347 |    0     |  0     |      0.019 | 53.2   |       0.349 |
| Timestral-5M@thr+pit          | zero-shot                            | median+hyst |                        |          0.347 |    0     |  0     |      0.039 | 51.167 |       0.351 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.08  |    0.017 |  0.027 |      0.028 | 30.418 |       0.352 |
| drift30@pit                   | zero-shot                            | median+hyst |                        |          0.104 |    0.017 |  0.025 |      0.012 | 32.661 |       0.355 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+hyst |                        |          0.355 |    0     |  0     |      0.015 | 55.017 |       0.357 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+hyst |                        |          0.355 |    0     |  0     |      0.039 | 51.4   |       0.359 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.174 |    0.017 |  0.019 |      0     | 41.356 |       0.365 |
| Timestral-5M+ew10@thr         | zero-shot                            | risk*       | {"p_on": 0.6, "k": 3}  |          0.201 |    0.017 |  0.017 |      0     | 45     |       0.367 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | risk*       | {"p_on": 0.6, "k": 3}  |          0.201 |    0.017 |  0.017 |      0     | 45.034 |       0.367 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.189 |    0.017 |  0.018 |      0     | 43.017 |       0.373 |
| drift30@thr                   | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.131 |    0.017 |  0.024 |      0.008 | 36.305 |       0.374 |
| Timestral-5M+ew10@thr         | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.201 |    0.017 |  0.018 |      0     | 44.864 |       0.376 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.201 |    0.017 |  0.018 |      0     | 44.881 |       0.376 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median      |                        |          0.344 |    0     |  0     |      0.324 | 35.75  |       0.376 |
| Transformer                   | supervised (5 seeds)                 | median+hyst | per seed               |          0.048 |    0.023 |  0.033 |      0.015 | 28.796 |       0.376 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | risk*       | {"p_on": 0.5, "k": 5}  |          0.197 |    0.017 |  0.018 |      0     | 43.305 |       0.38  |
| drift30+ew10@thr              | zero-shot                            | median+hyst |                        |          0.197 |    0.017 |  0.018 |      0.004 | 42.373 |       0.381 |
| drift30+ew10@thr              | zero-shot                            | median+k3   |                        |          0.185 |    0.017 |  0.02  |      0.004 | 40.373 |       0.386 |
| drift30+ew10@thr              | zero-shot                            | median      |                        |          0.201 |    0.017 |  0.018 |      0.019 | 41.678 |       0.386 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | risk*       | {"p_on": 0.65, "k": 1} |          0.212 |    0.017 |  0.018 |      0     | 43.678 |       0.387 |
| drift30+ew10@thr+pit          | zero-shot                            | median+k3   |                        |          0.212 |    0.017 |  0.018 |      0.008 | 43.831 |       0.396 |
| drift30+ew10@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.6, "k": 3}  |          0.158 |    0.017 |  0.024 |      0     | 38.661 |       0.4   |
| drift30+ew10@thr+pit          | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.151 |    0.017 |  0.026 |      0     | 37.831 |       0.409 |
| drift30+ew10@thr+pit          | zero-shot                            | median+hyst |                        |          0.243 |    0.017 |  0.017 |      0.008 | 45.881 |       0.411 |
| drift30@pit                   | zero-shot                            | median      |                        |          0.127 |    0.017 |  0.028 |      0.093 | 31.424 |       0.42  |
| TSMixer                       | supervised (5 seeds)                 | median      | per seed               |          0.107 |    0.02  |  0.029 |      0.256 | 26.641 |       0.421 |
| drift30@thr                   | zero-shot                            | median+hyst |                        |          0.251 |    0.017 |  0.017 |      0.039 | 41.508 |       0.421 |
| naive                         | zero-shot                            | risk*       | {"p_on": 0.15, "k": 3} |          0.247 |    0.017 |  0.018 |      0     | 47.627 |       0.422 |
| Timestral-5M@thr              | zero-shot                            | quantile*   | {"q": 0.7, "k": 5}     |          0.108 |    0.017 |  0.032 |      0     | 34.254 |       0.425 |
| Timestral-5M@thr              | zero-shot                            | risk*       | {"p_on": 0.7, "k": 5}  |          0.108 |    0.017 |  0.032 |      0     | 34.39  |       0.425 |
| Timestral-5M@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.65, "k": 5} |          0.108 |    0.017 |  0.032 |      0     | 34.203 |       0.425 |
| drift30+ew10@thr+pit          | zero-shot                            | median      |                        |          0.259 |    0.017 |  0.017 |      0.027 | 45.322 |       0.428 |
| LSTM                          | supervised (5 seeds)                 | median      | per seed               |          0.032 |    0.023 |  0.04  |      0.036 | 26.524 |       0.434 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median      |                        |          0.417 |    0     |  0     |      0.212 | 45.75  |       0.438 |
| drift30+ew10@thr              | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.139 |    0.017 |  0.03  |      0     | 37.288 |       0.439 |
| drift30+ew10@thr              | zero-shot                            | risk*       | {"p_on": 0.7, "k": 5}  |          0.147 |    0.017 |  0.03  |      0     | 37.441 |       0.447 |
| TCN                           | supervised (5 seeds)                 | median+hyst | per seed               |          0.039 |    0.027 |  0.042 |      0.005 | 27.773 |       0.459 |
| DAST                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.11  |    0.027 |  0.035 |      0.066 | 30.384 |       0.465 |
| Timestral-5M+cov@thr          | zero-shot                            | quantile*   | {"q": 0.7, "k": 5}     |          0.1   |    0.017 |  0.038 |      0     | 33.373 |       0.475 |
| drift30@pit                   | zero-shot                            | quantile*   | {"q": 0.3, "k": 3}     |          0.062 |    0.017 |  0.042 |      0.004 | 30.034 |       0.479 |
| drift30@pit                   | zero-shot                            | median+k3   |                        |          0.062 |    0.017 |  0.042 |      0.004 | 30.034 |       0.479 |
| Timestral-5M+cov@thr          | zero-shot                            | risk*       | {"p_on": 0.7, "k": 5}  |          0.104 |    0.017 |  0.038 |      0     | 33.559 |       0.479 |
| drift30@thr+pit               | zero-shot                            | median      |                        |          0.456 |    0     |  0     |      0.259 | 42.467 |       0.481 |
| Timestral-5M+ew10@pit         | zero-shot                            | median      |                        |          0.274 |    0.017 |  0.018 |      0.266 | 33.068 |       0.484 |
| naive@thr                     | zero-shot                            | risk*       | {"p_on": 0.45, "k": 1} |          0.22  |    0.017 |  0.027 |      0     | 43.966 |       0.487 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median      |                        |          0.479 |    0     |  0     |      0.17  | 51.383 |       0.496 |
| Transformer                   | supervised (5 seeds)                 | median      | per seed               |          0.057 |    0.033 |  0.043 |      0.086 | 27.339 |       0.497 |
| TSMixer                       | supervised (5 seeds)                 | median+k3   | per seed               |          0.025 |    0.033 |  0.048 |      0.009 | 26.435 |       0.509 |
| Timestral-5M+ew10@thr         | zero-shot                            | median      |                        |          0.456 |    0     |  0.003 |      0.208 | 47.217 |       0.51  |
| drift30@thr+pit               | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.073 |    0.033 |  0.044 |      0     | 32.638 |       0.515 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.169 |    0.022 |  0.034 |      0.024 | 39.429 |       0.515 |
| drift30@thr+pit               | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.069 |    0.033 |  0.045 |      0.012 | 31.983 |       0.521 |
| naive@thr+pit                 | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.17  |    0.033 |  0.035 |      0.027 | 39.466 |       0.523 |
| Timestral-5M+ew10@pit         | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.05  |    0.033 |  0.047 |      0.004 | 31.879 |       0.526 |
| Timestral-5M+ew10@pit         | zero-shot                            | risk*       | {"p_on": 0.65, "k": 3} |          0.042 |    0.033 |  0.049 |      0.004 | 30.414 |       0.535 |
| Timestral-5M+cov              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.066 |    0.033 |  0.048 |      0.015 | 31.017 |       0.542 |
| drift30@thr                   | zero-shot                            | risk*       | {"p_on": 0.9, "k": 2}  |          0.069 |    0.033 |  0.048 |      0     | 31.81  |       0.553 |
| drift30@thr                   | zero-shot                            | median      |                        |          0.371 |    0.017 |  0.017 |      0.189 | 39.559 |       0.556 |
| naive@thr+pit                 | zero-shot                            | risk*       | {"p_on": 0.6, "k": 2}  |          0.232 |    0.033 |  0.033 |      0.008 | 45.966 |       0.566 |
| Timestral-5M+cov+ew10         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.042 |    0.033 |  0.053 |      0.004 | 30.448 |       0.568 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median      |                        |          0.56  |    0     |  0     |      0.251 | 52.533 |       0.585 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median      |                        |          0.571 |    0     |  0     |      0.301 | 48.533 |       0.602 |
| naive@thr                     | zero-shot                            | quantile*   | {"q": 0.4, "k": 3}     |          0.158 |    0.033 |  0.044 |      0.027 | 37.259 |       0.603 |
| naive@thr+pit                 | zero-shot                            | median+k3   |                        |          0.263 |    0.033 |  0.034 |      0.054 | 45.328 |       0.61  |
| naive@pit                     | zero-shot                            | risk*       | {"p_on": 0.35, "k": 3} |          0.139 |    0.033 |  0.048 |      0.008 | 36.362 |       0.623 |
| naive@pit                     | zero-shot                            | quantile*   | {"q": 0.3, "k": 3}     |          0.151 |    0.033 |  0.048 |      0.015 | 37.224 |       0.627 |
| Timestral-5M@thr+pit          | zero-shot                            | median      |                        |          0.606 |    0     |  0     |      0.367 | 47.45  |       0.643 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.148 |    0.033 |  0.051 |      0.032 | 35.865 |       0.657 |
| Timestral-5M+cov@thr          | zero-shot                            | median      |                        |          0.463 |    0.017 |  0.017 |      0.301 | 42.61  |       0.66  |
| Timestral-5M@thr              | zero-shot                            | median      |                        |          0.467 |    0.017 |  0.017 |      0.293 | 43.271 |       0.663 |
| TCN                           | supervised (5 seeds)                 | median      | per seed               |          0.064 |    0.037 |  0.061 |      0.154 | 25.481 |       0.686 |
| Transformer                   | supervised (5 seeds)                 | median+k3   | per seed               |          0.025 |    0.043 |  0.067 |      0.005 | 26.341 |       0.699 |
| naive@pit                     | zero-shot                            | median+hyst |                        |          0.405 |    0.017 |  0.029 |      0.239 | 38.627 |       0.721 |
| HistGB                        | supervised (5 seeds)                 | median+hyst | per seed               |          0.087 |    0.04  |  0.065 |      0.04  | 30.004 |       0.741 |
| LSTM                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.021 |    0.043 |  0.072 |      0.005 | 25.229 |       0.743 |
| drift30@pit                   | zero-shot                            | risk*       | {"p_on": 0.1, "k": 5}  |          0.05  |    0.033 |  0.069 |      0.012 | 28.379 |       0.743 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.116 |    0.05  |  0.065 |      0     | 34.93  |       0.766 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.116 |    0.05  |  0.065 |      0     | 35.211 |       0.766 |
| Timestral-5M+cov@pit          | zero-shot                            | median      |                        |          0.533 |    0.017 |  0.018 |      0.579 | 32.627 |       0.774 |
| drift30                       | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.039 |    0.033 |  0.077 |      0.023 | 26.845 |       0.808 |
| DAST                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.039 |    0.05  |  0.078 |      0.013 | 26.839 |       0.822 |
| Timestral-5M@pit              | zero-shot                            | median      |                        |          0.525 |    0.017 |  0.027 |      0.56  | 30.831 |       0.848 |
| DAST                          | supervised (5 seeds)                 | median      | per seed               |          0.17  |    0.05  |  0.07  |      0.324 | 26.151 |       0.907 |
| CATT+TCT                      | supervised (5 seeds)                 | median+hyst | per seed               |          0.066 |    0.057 |  0.085 |      0.004 | 30.627 |       0.92  |
| CATT+TCT                      | supervised (5 seeds)                 | median      | per seed               |          0.096 |    0.057 |  0.087 |      0.055 | 29.919 |       0.968 |
| Timestral-5M                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 3}  |          0.039 |    0.067 |  0.104 |      0.008 | 28.357 |       1.081 |
| TCN                           | supervised (5 seeds)                 | median+k3   | per seed               |          0.022 |    0.063 |  0.111 |      0     | 24.485 |       1.136 |
| naive@pit                     | zero-shot                            | median+k3   |                        |          0.085 |    0.083 |  0.112 |      0     | 31.382 |       1.21  |
| CATT+TCT                      | supervised (5 seeds)                 | median+k3   | per seed               |          0.054 |    0.08  |  0.122 |      0.002 | 28.569 |       1.276 |
| naive@thr                     | zero-shot                            | median+hyst |                        |          0.212 |    0.067 |  0.105 |      0.224 | 28.786 |       1.285 |
| naive@thr+pit                 | zero-shot                            | median+hyst |                        |          1.023 |    0.017 |  0.021 |      0.664 | 51.322 |       1.298 |
| Timestral-5M+ew10             | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.042 |    0.1   |  0.126 |      0.012 | 28.259 |       1.302 |
| HistGB                        | supervised (5 seeds)                 | median      | per seed               |          0.183 |    0.067 |  0.116 |      0.376 | 24.419 |       1.376 |
| Timestral-5M                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.035 |    0.117 |  0.148 |      0.023 | 26.34  |       1.52  |
| HistGB                        | supervised (5 seeds)                 | median+k3   | per seed               |          0.029 |    0.093 |  0.15  |      0.005 | 26.107 |       1.525 |
| Timestral-5M+cov              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.042 |    0.117 |  0.149 |      0.039 | 27.057 |       1.538 |
| Ridge                         | supervised (5 seeds)                 | median+hyst | per seed               |          0.004 |    0.1   |  0.162 |      0.012 | 21.278 |       1.63  |
| drift30+ew10@pit              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.015 |    0.133 |  0.185 |      0.004 | 24.942 |       1.866 |
| Timestral-5M+cov+ew10         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.008 |    0.133 |  0.186 |      0.004 | 24.654 |       1.866 |
| drift30                       | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.008 |    0.133 |  0.186 |      0.004 | 23.827 |       1.866 |
| drift30+ew10@pit              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.012 |    0.15  |  0.203 |      0     | 24.706 |       2.045 |
| drift30+ew10@pit              | zero-shot                            | median+hyst |                        |          0.012 |    0.15  |  0.203 |      0     | 24.706 |       2.045 |
| drift30+ew10@pit              | zero-shot                            | median      |                        |          0.019 |    0.15  |  0.203 |      0.008 | 24.49  |       2.053 |
| naive@pit                     | zero-shot                            | median      |                        |          0.923 |    0.05  |  0.109 |      1.224 | 27.351 |       2.137 |
| naive                         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.081 |    0.15  |  0.219 |      0.127 | 24.176 |       2.285 |
| drift30+ew10                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.012 |    0.183 |  0.236 |      0     | 23.878 |       2.37  |
| naive@thr                     | zero-shot                            | median+k3   |                        |          0.031 |    0.167 |  0.236 |      0.023 | 25.14  |       2.392 |
| Ridge                         | supervised (5 seeds)                 | median      | per seed               |          0.004 |    0.15  |  0.238 |      0.097 | 19.49  |       2.397 |
| Timestral-5M+ew10             | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.004 |    0.217 |  0.255 |      0     | 23.362 |       2.554 |
| drift30+ew10@pit              | zero-shot                            | median+k3   |                        |          0.012 |    0.183 |  0.255 |      0     | 23.184 |       2.562 |
| drift30+ew10                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.008 |    0.183 |  0.256 |      0     | 22.061 |       2.566 |
| drift30+ew10                  | zero-shot                            | median+hyst |                        |          0.004 |    0.183 |  0.268 |      0     | 21.306 |       2.679 |
| drift30+ew10                  | zero-shot                            | median      |                        |          0.004 |    0.183 |  0.268 |      0     | 21.306 |       2.679 |
| naive@thr+pit                 | zero-shot                            | median      |                        |          2.243 |    0.017 |  0.025 |      2.201 | 38.864 |       2.713 |
| hi-direct                     | zero-shot                            | median+hyst |                        |          0.039 |    0.183 |  0.268 |      0.073 | 22.776 |       2.721 |
| drift30                       | zero-shot                            | median+hyst |                        |          0.004 |    0.2   |  0.275 |      0.008 | 21.417 |       2.755 |
| naive@thr                     | zero-shot                            | median      |                        |          0.332 |    0.15  |  0.237 |      0.726 | 23.451 |       2.771 |
| Ridge                         | supervised (5 seeds)                 | median+k3   | per seed               |          0.004 |    0.183 |  0.285 |      0.004 | 19.286 |       2.854 |
| Timestral-5M                  | zero-shot                            | median+hyst |                        |          0     |    0.233 |  0.302 |      0.012 | 21.283 |       3.018 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+hyst |                        |          0.008 |    0.217 |  0.303 |      0.004 | 21.213 |       3.041 |
| drift30                       | zero-shot                            | median      |                        |          0.004 |    0.233 |  0.308 |      0.054 | 20.935 |       3.084 |
| Timestral-5M+cov+ew10         | zero-shot                            | median      |                        |          0.008 |    0.233 |  0.327 |      0.042 | 20.587 |       3.279 |
| Timestral-5M+cov              | zero-shot                            | median+hyst |                        |          0.004 |    0.25  |  0.338 |      0.008 | 21.333 |       3.38  |
| Timestral-5M+ew10             | zero-shot                            | median+hyst |                        |          0     |    0.233 |  0.339 |      0     | 19.761 |       3.392 |
| Timestral-5M                  | zero-shot                            | median      |                        |          0     |    0.25  |  0.366 |      0.1   | 19.311 |       3.668 |
| Timestral-5M+cov              | zero-shot                            | median      |                        |          0.004 |    0.267 |  0.366 |      0.085 | 20.25  |       3.671 |
| drift30+ew10                  | zero-shot                            | median+k3   |                        |          0.004 |    0.267 |  0.378 |      0     | 19.682 |       3.779 |
| Timestral-5M+ew10             | zero-shot                            | median      |                        |          0     |    0.267 |  0.384 |      0.042 | 19.023 |       3.846 |
| drift30                       | zero-shot                            | median+k3   |                        |          0     |    0.317 |  0.402 |      0     | 19.634 |       4.017 |
| Timestral-5M                  | zero-shot                            | median+k3   |                        |          0     |    0.317 |  0.419 |      0     | 18.951 |       4.192 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+k3   |                        |          0.004 |    0.333 |  0.441 |      0     | 19.2   |       4.412 |
| Timestral-5M+cov              | zero-shot                            | median+k3   |                        |          0     |    0.35  |  0.451 |      0.004 | 19.205 |       4.509 |
| Timestral-5M+ew10             | zero-shot                            | median+k3   |                        |          0     |    0.333 |  0.467 |      0     | 17.7   |       4.667 |
| hi-direct                     | zero-shot                            | median      |                        |          0.05  |    0.317 |  0.463 |      0.413 | 17.707 |       4.725 |
| hi-direct                     | zero-shot                            | median+k3   |                        |          0.004 |    0.35  |  0.475 |      0.004 | 18.41  |       4.754 |
| naive                         | zero-shot                            | median+hyst |                        |          0     |    0.8   |  0.867 |      0.012 | 13.583 |       8.676 |
| naive                         | zero-shot                            | median      |                        |          0     |    0.9   |  0.944 |      0.039 | 11.167 |       9.446 |
| naive                         | zero-shot                            | median+k3   |                        |          0     |    0.95  |  0.978 |      0     |  8.667 |       9.783 |

## CMAPSS-FD003

| model                         | family                               | rule        | params                 |   false_alarms |   missed |   late |   realarms |    lead |   objective |
|:------------------------------|:-------------------------------------|:------------|:-----------------------|---------------:|---------:|-------:|-----------:|--------:|------------:|
| TSMixer                       | supervised (5 seeds)                 | median+hyst | per seed               |          0.002 |    0.01  |  0.012 |      0     |  31.637 |       0.122 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.007 |    0.017 |  0.017 |      0     |  32.332 |       0.173 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.01  |    0.017 |  0.018 |      0     |  32.483 |       0.193 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.02  |    0.017 |  0.019 |      0     |  32.416 |       0.212 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+k3   |                        |          0.22  |    0     |  0     |      0     |  47.95  |       0.22  |
| TSMixer                       | supervised (5 seeds)                 | median      | per seed               |          0.002 |    0.02  |  0.022 |      0.102 |  29.945 |       0.232 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+k3   |                        |          0.24  |    0     |  0     |      0     |  49.25  |       0.24  |
| DAST                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.01  |    0.02  |  0.024 |      0.002 |  31.587 |       0.245 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+hyst |                        |          0.23  |    0     |  0.002 |      0     |  48.35  |       0.255 |
| Timestral-5M+cov@thr          | zero-shot                            | median+hyst |                        |          0.23  |    0     |  0.002 |      0.03  |  46.3   |       0.258 |
| Timestral-5M@thr              | zero-shot                            | median+hyst |                        |          0.25  |    0     |  0.002 |      0.02  |  46.6   |       0.277 |
| drift30+ew10@thr              | zero-shot                            | median+hyst |                        |          0.16  |    0     |  0.012 |      0     |  43.2   |       0.285 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+k3   |                        |          0.29  |    0     |  0     |      0     |  51.1   |       0.29  |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+hyst |                        |          0.29  |    0     |  0     |      0.01  |  51.75  |       0.291 |
| drift30+ew10@thr+pit          | zero-shot                            | median+hyst |                        |          0.22  |    0     |  0.008 |      0.01  |  46.6   |       0.296 |
| drift30+ew10@thr+pit          | zero-shot                            | median      |                        |          0.22  |    0     |  0.008 |      0.02  |  46.2   |       0.297 |
| drift30@thr+pit               | zero-shot                            | median+hyst |                        |          0.27  |    0     |  0.002 |      0.03  |  46.2   |       0.298 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+hyst |                        |          0.3   |    0     |  0     |      0.01  |  52.4   |       0.301 |
| Timestral-5M@thr+pit          | zero-shot                            | median+hyst |                        |          0.31  |    0     |  0     |      0.04  |  50.35  |       0.314 |
| drift30+ew10@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.5, "k": 5}  |          0.19  |    0     |  0.012 |      0.01  |  43.15  |       0.316 |
| drift30+ew10@thr              | zero-shot                            | median      |                        |          0.19  |    0     |  0.012 |      0.03  |  42.25  |       0.318 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+hyst |                        |          0.32  |    0     |  0     |      0.02  |  54.4   |       0.322 |
| drift30+ew10@thr+pit          | zero-shot                            | median+k3   |                        |          0.2   |    0     |  0.012 |      0.01  |  44.6   |       0.326 |
| drift30@thr+pit               | zero-shot                            | median+k3   |                        |          0.2   |    0     |  0.012 |      0.02  |  42.55  |       0.327 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0     |    0.033 |  0.033 |      0     |  29.987 |       0.333 |
| drift30+ew10@thr              | zero-shot                            | median+k3   |                        |          0.16  |    0     |  0.017 |      0     |  41.2   |       0.335 |
| drift30+ew10@thr              | zero-shot                            | quantile*   | {"q": 0.4, "k": 3}     |          0.16  |    0     |  0.017 |      0     |  41.8   |       0.335 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+hyst |                        |          0.19  |    0     |  0.015 |      0     |  41.8   |       0.34  |
| drift30@thr                   | zero-shot                            | median+k3   |                        |          0.17  |    0     |  0.017 |      0.01  |  41.9   |       0.346 |
| drift30+ew10@thr              | zero-shot                            | risk*       | {"p_on": 0.5, "k": 3}  |          0.17  |    0     |  0.017 |      0.01  |  41.25  |       0.346 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+hyst |                        |          0.32  |    0     |  0.002 |      0.02  |  50.65  |       0.347 |
| Timestral-5M+cov@thr          | zero-shot                            | median+k3   |                        |          0.18  |    0     |  0.017 |      0     |  42.8   |       0.355 |
| DAST                          | supervised (5 seeds)                 | median      | per seed               |          0.012 |    0.03  |  0.034 |      0.07  |  30.306 |       0.359 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.19  |    0     |  0.017 |      0     |  42.1   |       0.365 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.19  |    0     |  0.017 |      0     |  42.1   |       0.365 |
| drift30+ew10@thr+pit          | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.19  |    0     |  0.017 |      0.01  |  42.2   |       0.366 |
| Timestral-5M@thr+pit          | zero-shot                            | median+k3   |                        |          0.22  |    0     |  0.015 |      0     |  45.95  |       0.37  |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+k3   |                        |          0.2   |    0     |  0.017 |      0     |  45.1   |       0.375 |
| Timestral-5M+cov@thr          | zero-shot                            | quantile*   | {"q": 0.4, "k": 5}     |          0.18  |    0     |  0.02  |      0     |  42.45  |       0.38  |
| drift30@thr+pit               | zero-shot                            | risk*       | {"p_on": 0.55, "k": 5} |          0.16  |    0     |  0.022 |      0     |  38.8   |       0.385 |
| drift30@thr                   | zero-shot                            | median+hyst |                        |          0.26  |    0     |  0.012 |      0.05  |  44.85  |       0.39  |
| drift30@thr                   | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.17  |    0     |  0.022 |      0.01  |  39     |       0.396 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+k3   |                        |          0.25  |    0     |  0.015 |      0     |  47.7   |       0.4   |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | risk*       | {"p_on": 0.65, "k": 2} |          0.18  |    0     |  0.022 |      0     |  41.75  |       0.405 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median      |                        |          0.28  |    0     |  0.012 |      0.11  |  46.65  |       0.416 |
| Timestral-5M+cov@thr          | zero-shot                            | median      |                        |          0.29  |    0     |  0.012 |      0.16  |  44.2   |       0.431 |
| drift30@thr+pit               | zero-shot                            | median      |                        |          0.36  |    0     |  0.008 |      0.18  |  43.75  |       0.453 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median      |                        |          0.45  |    0     |  0     |      0.18  |  50.55  |       0.468 |
| Timestral-5M@thr              | zero-shot                            | median      |                        |          0.35  |    0     |  0.012 |      0.18  |  43.2   |       0.493 |
| Timestral-5M+cov@pit          | zero-shot                            | median+hyst |                        |          0.27  |    0     |  0.022 |      0.04  |  41.55  |       0.499 |
| drift30@thr                   | zero-shot                            | median      |                        |          0.37  |    0     |  0.012 |      0.2   |  43     |       0.515 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median      |                        |          0.51  |    0     |  0     |      0.22  |  53.1   |       0.532 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.023 |    0.05  |  0.051 |      0.003 |  31.837 |       0.532 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.01  |    0.05  |  0.052 |      0     |  31.269 |       0.535 |
| Timestral-5M+ew10@thr         | zero-shot                            | median      |                        |          0.44  |    0     |  0.01  |      0.18  |  49.05  |       0.558 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median      |                        |          0.46  |    0     |  0.008 |      0.25  |  48.3   |       0.56  |
| Timestral-5M@thr+pit          | zero-shot                            | median      |                        |          0.45  |    0     |  0.01  |      0.25  |  46.5   |       0.575 |
| TSMixer                       | supervised (5 seeds)                 | median+k3   | per seed               |          0.002 |    0.06  |  0.064 |      0     |  28.612 |       0.642 |
| CATT+TCT                      | supervised (5 seeds)                 | median+hyst | per seed               |          0     |    0.06  |  0.064 |      0     |  29.967 |       0.645 |
| CATT+TCT                      | supervised (5 seeds)                 | median      | per seed               |          0     |    0.07  |  0.074 |      0.014 |  29.817 |       0.746 |
| naive@thr                     | zero-shot                            | quantile*   | {"q": 0.4, "k": 3}     |          0.11  |    0.05  |  0.068 |      0     |  35.158 |       0.785 |
| DAST                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.004 |    0.07  |  0.078 |      0     |  28.718 |       0.789 |
| Timestral-5M+ew10@pit         | zero-shot                            | quantile*   | {"q": 0.6, "k": 1}     |          0.14  |    0.05  |  0.068 |      0     |  38.158 |       0.815 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+k3   |                        |          0.12  |    0.05  |  0.07  |      0     |  38.421 |       0.82  |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | quantile*   | {"q": 0.5, "k": 3}     |          0.12  |    0.05  |  0.07  |      0     |  38.421 |       0.82  |
| Timestral-5M+ew10@pit         | zero-shot                            | median+hyst |                        |          0.19  |    0.05  |  0.065 |      0     |  39.053 |       0.84  |
| Timestral-5M@thr              | zero-shot                            | median+k3   |                        |          0.18  |    0.05  |  0.068 |      0     |  43.263 |       0.855 |
| naive@thr+pit                 | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.18  |    0.05  |  0.068 |      0.02  |  40.158 |       0.857 |
| naive@pit                     | zero-shot                            | median+hyst |                        |          0.2   |    0.05  |  0.065 |      0.09  |  38.368 |       0.859 |
| Timestral-5M@thr+pit          | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.14  |    0.05  |  0.072 |      0     |  38.316 |       0.865 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | risk*       | {"p_on": 0.55, "k": 5} |          0.17  |    0.05  |  0.07  |      0     |  42.842 |       0.87  |
| Timestral-5M+cov@thr          | zero-shot                            | risk*       | {"p_on": 0.45, "k": 5} |          0.17  |    0.05  |  0.07  |      0     |  42.368 |       0.87  |
| naive@thr+pit                 | zero-shot                            | median+k3   |                        |          0.22  |    0.05  |  0.065 |      0     |  45.789 |       0.87  |
| naive@thr+pit                 | zero-shot                            | median+hyst |                        |          0.8   |    0     |  0.002 |      0.45  |  50.85  |       0.87  |
| Timestral-5M@thr              | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.16  |    0.05  |  0.072 |      0     |  40.316 |       0.885 |
| Timestral-5M@thr              | zero-shot                            | risk*       | {"p_on": 0.5, "k": 5}  |          0.16  |    0.05  |  0.072 |      0     |  40.947 |       0.885 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.06  |    0.067 |  0.083 |      0     |  34.519 |       0.893 |
| Timestral-5M@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.55, "k": 5} |          0.17  |    0.05  |  0.072 |      0     |  42.158 |       0.895 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.17  |    0.05  |  0.072 |      0     |  40.158 |       0.895 |
| Timestral-5M+ew10@pit         | zero-shot                            | risk*       | {"p_on": 0.7, "k": 1}  |          0.1   |    0.05  |  0.08  |      0     |  36.474 |       0.9   |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median      |                        |          0.24  |    0.05  |  0.065 |      0.12  |  38.842 |       0.902 |
| Timestral-5M+ew10@thr         | zero-shot                            | quantile*   | {"q": 0.7, "k": 5}     |          0.19  |    0.05  |  0.072 |      0     |  42.421 |       0.915 |
| Timestral-5M+cov@pit          | zero-shot                            | quantile*   | {"q": 0.4, "k": 5}     |          0.13  |    0.05  |  0.082 |      0     |  37.053 |       0.955 |
| Timestral-5M+ew10@pit         | zero-shot                            | median+k3   |                        |          0.1   |    0.05  |  0.088 |      0     |  35.263 |       0.975 |
| Timestral-5M@pit              | zero-shot                            | quantile*   | {"q": 0.4, "k": 5}     |          0.12  |    0.05  |  0.09  |      0     |  35.526 |       1.02  |
| Timestral-5M+ew10@pit         | zero-shot                            | median      |                        |          0.27  |    0.05  |  0.075 |      0.16  |  36.579 |       1.036 |
| TCN                           | supervised (5 seeds)                 | median+hyst | per seed               |          0.006 |    0.1   |  0.11  |      0.008 |  28.995 |       1.102 |
| Timestral-5M@pit              | zero-shot                            | median+hyst |                        |          0.33  |    0.05  |  0.078 |      0.1   |  38.474 |       1.115 |
| drift30@thr+pit               | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.14  |    0.1   |  0.1   |      0     |  38.222 |       1.14  |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.14  |    0.1   |  0.1   |      0     |  40.222 |       1.14  |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.14  |    0.1   |  0.1   |      0.01  |  39.722 |       1.141 |
| Timestral-5M+ew10@thr         | zero-shot                            | risk*       | {"p_on": 0.9, "k": 3}  |          0.15  |    0.1   |  0.1   |      0     |  41.056 |       1.15  |
| drift30@thr                   | zero-shot                            | risk*       | {"p_on": 0.8, "k": 5}  |          0.1   |    0.1   |  0.105 |      0     |  37.056 |       1.15  |
| CATT+TCT                      | supervised (5 seeds)                 | median+k3   | per seed               |          0     |    0.11  |  0.116 |      0     |  28.172 |       1.165 |
| naive@pit                     | zero-shot                            | quantile*   | {"q": 0.6, "k": 1}     |          0.16  |    0.1   |  0.1   |      0.1   |  37.167 |       1.17  |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.18  |    0.1   |  0.1   |      0     |  42.944 |       1.18  |
| Timestral-5M+cov@pit          | zero-shot                            | median      |                        |          0.43  |    0.05  |  0.075 |      0.32  |  36.158 |       1.212 |
| HistGB                        | supervised (5 seeds)                 | median+hyst | per seed               |          0.004 |    0.11  |  0.125 |      0.01  |  27.812 |       1.255 |
| naive@pit                     | zero-shot                            | median      |                        |          0.44  |    0.05  |  0.08  |      0.64  |  30.684 |       1.304 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | risk*       | {"p_on": 0.6, "k": 3}  |          0.1   |    0.1   |  0.132 |      0     |  36.5   |       1.425 |
| LSTM                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.008 |    0.14  |  0.149 |      0     |  28.878 |       1.498 |
| naive@pit                     | zero-shot                            | median+k3   |                        |          0.04  |    0.15  |  0.155 |      0     |  33.176 |       1.59  |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.023 |    0.133 |  0.158 |      0     |  28.544 |       1.598 |
| LSTM                          | supervised (5 seeds)                 | median      | per seed               |          0.008 |    0.15  |  0.159 |      0.036 |  27.75  |       1.602 |
| naive@pit                     | zero-shot                            | risk*       | {"p_on": 0.7, "k": 1}  |          0.11  |    0.15  |  0.15  |      0.02  |  38.176 |       1.612 |
| drift30@pit                   | zero-shot                            | median+hyst |                        |          0.04  |    0.15  |  0.162 |      0     |  33.706 |       1.665 |
| drift30@pit                   | zero-shot                            | median      |                        |          0.04  |    0.15  |  0.162 |      0.02  |  33.235 |       1.667 |
| naive                         | zero-shot                            | risk*       | {"p_on": 0.2, "k": 1}  |          0.08  |    0.15  |  0.16  |      0     |  36.529 |       1.68  |
| drift30@pit                   | zero-shot                            | risk*       | {"p_on": 0.75, "k": 2} |          0.04  |    0.15  |  0.168 |      0     |  32.765 |       1.715 |
| drift30@pit                   | zero-shot                            | quantile*   | {"q": 0.3, "k": 2}     |          0.04  |    0.15  |  0.168 |      0     |  32.706 |       1.715 |
| Timestral-5M@pit              | zero-shot                            | median      |                        |          0.47  |    0.1   |  0.125 |      0.37  |  35.556 |       1.757 |
| HistGB                        | supervised (5 seeds)                 | median      | per seed               |          0.004 |    0.14  |  0.182 |      0.202 |  23.389 |       1.839 |
| TCN                           | supervised (5 seeds)                 | median      | per seed               |          0.006 |    0.17  |  0.187 |      0.23  |  24.511 |       1.899 |
| Timestral-5M+cov@pit          | zero-shot                            | median+k3   |                        |          0.09  |    0.15  |  0.182 |      0     |  36.882 |       1.915 |
| Timestral-5M@pit              | zero-shot                            | median+k3   |                        |          0.07  |    0.15  |  0.185 |      0     |  35.118 |       1.92  |
| Transformer                   | supervised (5 seeds)                 | median+hyst | per seed               |          0.01  |    0.19  |  0.202 |      0.004 |  30.546 |       2.035 |
| naive@thr+pit                 | zero-shot                            | median      |                        |          1.78  |    0     |  0.01  |      1.6   |  39.8   |       2.04  |
| drift30                       | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.01  |    0.2   |  0.212 |      0     |  30.562 |       2.135 |
| LSTM                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.002 |    0.2   |  0.215 |      0     |  26.587 |       2.152 |
| naive@thr                     | zero-shot                            | risk*       | {"p_on": 0.55, "k": 1} |          0.07  |    0.2   |  0.212 |      0     |  35.562 |       2.195 |
| drift30@pit                   | zero-shot                            | median+k3   |                        |          0.03  |    0.2   |  0.217 |      0     |  32.625 |       2.205 |
| Timestral-5M                  | zero-shot                            | risk*       | {"p_on": 0.15, "k": 1} |          0.08  |    0.2   |  0.212 |      0.03  |  36.125 |       2.208 |
| Timestral-5M+cov              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 3}  |          0.06  |    0.2   |  0.215 |      0     |  35.812 |       2.21  |
| Timestral-5M+cov+ew10         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.06  |    0.2   |  0.215 |      0     |  36.5   |       2.21  |
| Timestral-5M+cov@pit          | zero-shot                            | risk*       | {"p_on": 0.65, "k": 3} |          0.06  |    0.2   |  0.215 |      0     |  35.812 |       2.21  |
| naive@thr+pit                 | zero-shot                            | risk*       | {"p_on": 0.8, "k": 1}  |          0.07  |    0.2   |  0.215 |      0     |  34.875 |       2.22  |
| Timestral-5M@pit              | zero-shot                            | risk*       | {"p_on": 0.7, "k": 1}  |          0.1   |    0.2   |  0.212 |      0.02  |  37.5   |       2.227 |
| naive@thr                     | zero-shot                            | median+hyst |                        |          0.12  |    0.2   |  0.212 |      0.09  |  32.312 |       2.254 |
| Transformer                   | supervised (5 seeds)                 | median      | per seed               |          0.01  |    0.22  |  0.227 |      0.056 |  29.258 |       2.291 |
| Transformer                   | supervised (5 seeds)                 | median+k3   | per seed               |          0.002 |    0.22  |  0.235 |      0     |  28.32  |       2.352 |
| TCN                           | supervised (5 seeds)                 | median+k3   | per seed               |          0     |    0.21  |  0.242 |      0     |  23.269 |       2.42  |
| Timestral-5M+ew10             | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.03  |    0.25  |  0.25  |      0.01  |  32.6   |       2.531 |
| HistGB                        | supervised (5 seeds)                 | median+k3   | per seed               |          0     |    0.24  |  0.288 |      0     |  22.572 |       2.88  |
| Timestral-5M+cov+ew10         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.01  |    0.3   |  0.3   |      0     |  31.143 |       3.01  |
| Timestral-5M                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.03  |    0.3   |  0.3   |      0     |  32.429 |       3.03  |
| Timestral-5M+cov              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.04  |    0.3   |  0.3   |      0     |  35.929 |       3.04  |
| naive@thr                     | zero-shot                            | median      |                        |          0.18  |    0.25  |  0.283 |      0.41  |  27.733 |       3.046 |
| drift30+ew10@pit              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0     |    0.3   |  0.31  |      0     |  27.929 |       3.1   |
| Ridge                         | supervised (5 seeds)                 | median+hyst | per seed               |          0     |    0.3   |  0.33  |      0     |  22.714 |       3.3   |
| naive@thr                     | zero-shot                            | median+k3   |                        |          0.03  |    0.3   |  0.352 |      0     |  27.643 |       3.555 |
| Timestral-5M+cov              | zero-shot                            | median+hyst |                        |          0     |    0.35  |  0.358 |      0     |  28.615 |       3.575 |
| drift30+ew10@pit              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.35  |  0.365 |      0     |  27.231 |       3.65  |
| drift30                       | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.35  |  0.365 |      0     |  26.692 |       3.65  |
| drift30+ew10@pit              | zero-shot                            | median+hyst |                        |          0     |    0.35  |  0.365 |      0     |  27.231 |       3.65  |
| drift30+ew10@pit              | zero-shot                            | median      |                        |          0     |    0.35  |  0.365 |      0     |  27.231 |       3.65  |
| drift30+ew10                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0     |    0.35  |  0.368 |      0     |  26.615 |       3.675 |
| drift30+ew10@pit              | zero-shot                            | median+k3   |                        |          0     |    0.35  |  0.38  |      0     |  25.231 |       3.8   |
| Ridge                         | supervised (5 seeds)                 | median      | per seed               |          0     |    0.35  |  0.39  |      0.04  |  20.846 |       3.904 |
| Timestral-5M+ew10             | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.4   |  0.41  |      0     |  26.917 |       4.1   |
| Timestral-5M+cov+ew10         | zero-shot                            | median      |                        |          0     |    0.4   |  0.41  |      0.01  |  24.75  |       4.101 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+hyst |                        |          0     |    0.4   |  0.41  |      0.01  |  24.75  |       4.101 |
| Timestral-5M+cov              | zero-shot                            | median      |                        |          0     |    0.4   |  0.418 |      0.11  |  25.167 |       4.186 |
| Timestral-5M                  | zero-shot                            | median+hyst |                        |          0     |    0.4   |  0.42  |      0     |  25.833 |       4.2   |
| Timestral-5M                  | zero-shot                            | median      |                        |          0     |    0.4   |  0.42  |      0.05  |  24.167 |       4.205 |
| drift30                       | zero-shot                            | median+hyst |                        |          0     |    0.4   |  0.425 |      0     |  24.5   |       4.25  |
| drift30                       | zero-shot                            | median      |                        |          0     |    0.4   |  0.425 |      0     |  24.5   |       4.25  |
| drift30+ew10                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.4   |  0.428 |      0     |  25     |       4.275 |
| drift30+ew10                  | zero-shot                            | median      |                        |          0     |    0.4   |  0.432 |      0     |  24.5   |       4.325 |
| drift30+ew10                  | zero-shot                            | median+hyst |                        |          0     |    0.4   |  0.432 |      0     |  24.5   |       4.325 |
| drift30                       | zero-shot                            | median+k3   |                        |          0     |    0.4   |  0.44  |      0     |  22.5   |       4.4   |
| hi-direct                     | zero-shot                            | median+hyst |                        |          0     |    0.4   |  0.445 |      0.02  |  23.75  |       4.452 |
| drift30+ew10                  | zero-shot                            | median+k3   |                        |          0     |    0.4   |  0.447 |      0     |  22.5   |       4.475 |
| Timestral-5M+cov              | zero-shot                            | median+k3   |                        |          0     |    0.45  |  0.467 |      0     |  23.545 |       4.675 |
| Ridge                         | supervised (5 seeds)                 | median+k3   | per seed               |          0     |    0.4   |  0.47  |      0     |  19.667 |       4.7   |
| Timestral-5M+cov+ew10         | zero-shot                            | median+k3   |                        |          0     |    0.45  |  0.472 |      0     |  22.727 |       4.725 |
| Timestral-5M+ew10             | zero-shot                            | median+hyst |                        |          0     |    0.45  |  0.48  |      0     |  23.545 |       4.8   |
| Timestral-5M+ew10             | zero-shot                            | median      |                        |          0     |    0.45  |  0.48  |      0.01  |  23.364 |       4.801 |
| Timestral-5M                  | zero-shot                            | median+k3   |                        |          0     |    0.45  |  0.483 |      0     |  22.091 |       4.825 |
| naive                         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0     |    0.45  |  0.492 |      0.03  |  23.818 |       4.928 |
| Timestral-5M+ew10             | zero-shot                            | median+k3   |                        |          0     |    0.45  |  0.495 |      0     |  21.364 |       4.95  |
| hi-direct                     | zero-shot                            | median      |                        |          0     |    0.55  |  0.615 |      0.14  |  20.333 |       6.164 |
| hi-direct                     | zero-shot                            | median+k3   |                        |          0     |    0.55  |  0.622 |      0     |  20.556 |       6.225 |
| naive                         | zero-shot                            | median+hyst |                        |          0     |    0.75  |  0.862 |      0     |  11     |       8.625 |
| naive                         | zero-shot                            | median      |                        |          0     |    0.9   |  0.955 |      0.03  |   9     |       9.553 |
| naive                         | zero-shot                            | median+k3   |                        |          0     |    1     |  1     |      0     | nan     |      10     |

## CMAPSS-FD004

| model                         | family                               | rule        | params                 |   false_alarms |   missed |   late |   realarms |   lead |   objective |
|:------------------------------|:-------------------------------------|:------------|:-----------------------|---------------:|---------:|-------:|-----------:|-------:|------------:|
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+hyst |                        |          0.234 |    0.019 |  0.019 |      0.012 | 43.039 |       0.427 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+hyst |                        |          0.246 |    0.019 |  0.019 |      0.012 | 44.098 |       0.439 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.093 |    0.038 |  0.045 |      0.019 | 31.527 |       0.543 |
| naive@thr                     | zero-shot                            | quantile*   | {"q": 0.3, "k": 3}     |          0.25  |    0.019 |  0.031 |      0.048 | 40.49  |       0.563 |
| naive@thr+pit                 | zero-shot                            | quantile*   | {"q": 0.4, "k": 3}     |          0.198 |    0.019 |  0.038 |      0.036 | 37.431 |       0.576 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median      |                        |          0.343 |    0.019 |  0.023 |      0.185 | 40.196 |       0.592 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median      |                        |          0.387 |    0.019 |  0.019 |      0.198 | 41.588 |       0.599 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+k3   |                        |          0.214 |    0.038 |  0.04  |      0.008 | 39.98  |       0.618 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+k3   |                        |          0.23  |    0.038 |  0.039 |      0.012 | 41.96  |       0.625 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.087 |    0.038 |  0.056 |      0.019 | 30.027 |       0.653 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+hyst |                        |          0.21  |    0.038 |  0.044 |      0.028 | 38.48  |       0.655 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | risk*       | {"p_on": 0.55, "k": 5} |          0.165 |    0.038 |  0.053 |      0.004 | 36.7   |       0.695 |
| naive@thr                     | zero-shot                            | risk*       | {"p_on": 0.35, "k": 2} |          0.173 |    0.038 |  0.054 |      0     | 37.32  |       0.712 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+hyst |                        |          0.194 |    0.038 |  0.055 |      0.028 | 36.94  |       0.744 |
| naive@pit                     | zero-shot                            | risk*       | {"p_on": 0.3, "k": 2}  |          0.198 |    0.038 |  0.055 |      0.024 | 36.94  |       0.748 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+hyst |                        |          0.286 |    0.038 |  0.046 |      0.089 | 41.24  |       0.757 |
| Timestral-5M@thr+pit          | zero-shot                            | median+hyst |                        |          0.286 |    0.038 |  0.047 |      0.101 | 40.48  |       0.768 |
| Timestral-5M+cov@pit          | zero-shot                            | risk*       | {"p_on": 0.25, "k": 5} |          0.214 |    0.058 |  0.063 |      0.016 | 39.469 |       0.85  |
| Timestral-5M+ew10@thr         | zero-shot                            | risk*       | {"p_on": 0.5, "k": 3}  |          0.145 |    0.058 |  0.072 |      0.004 | 35.878 |       0.867 |
| Timestral-5M+ew10@thr         | zero-shot                            | quantile*   | {"q": 0.5, "k": 3}     |          0.145 |    0.058 |  0.072 |      0.008 | 35.673 |       0.867 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+k3   |                        |          0.145 |    0.058 |  0.072 |      0.008 | 35.673 |       0.867 |
| naive                         | zero-shot                            | risk*       | {"p_on": 0.2, "k": 2}  |          0.169 |    0.058 |  0.073 |      0     | 37.245 |       0.9   |
| Timestral-5M+cov@pit          | zero-shot                            | median+hyst |                        |          0.27  |    0.058 |  0.062 |      0.101 | 36.898 |       0.905 |
| drift30+ew10@thr+pit          | zero-shot                            | median+hyst |                        |          0.181 |    0.077 |  0.077 |      0.02  | 37.792 |       0.953 |
| drift30+ew10@thr+pit          | zero-shot                            | median      |                        |          0.185 |    0.077 |  0.077 |      0.024 | 37.792 |       0.957 |
| drift30@thr+pit               | zero-shot                            | median+hyst |                        |          0.214 |    0.077 |  0.077 |      0.044 | 38.104 |       0.987 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+k3   |                        |          0.185 |    0.077 |  0.081 |      0.008 | 38.438 |       0.994 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median      |                        |          0.444 |    0.038 |  0.052 |      0.347 | 38.02  |       0.997 |
| Timestral-5M+ew10@thr         | zero-shot                            | median      |                        |          0.27  |    0.058 |  0.071 |      0.165 | 36.735 |       0.998 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | risk*       | {"p_on": 0.55, "k": 5} |          0.149 |    0.077 |  0.086 |      0.004 | 35.188 |       1.005 |
| LSTM                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.044 |    0.069 |  0.096 |      0.02  | 26.402 |       1.006 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | risk*       | {"p_on": 0.15, "k": 3} |          0.21  |    0.077 |  0.08  |      0.04  | 38     |       1.012 |
| naive@thr+pit                 | zero-shot                            | median+k3   |                        |          0.157 |    0.077 |  0.089 |      0.036 | 34     |       1.055 |
| drift30@thr                   | zero-shot                            | median+hyst |                        |          0.157 |    0.077 |  0.09  |      0.028 | 33.708 |       1.064 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median      |                        |          0.27  |    0.058 |  0.078 |      0.153 | 35.633 |       1.064 |
| Transformer                   | supervised (5 seeds)                 | median+hyst | per seed               |          0.042 |    0.081 |  0.103 |      0.015 | 26.386 |       1.078 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.145 |    0.077 |  0.097 |      0.008 | 35.479 |       1.117 |
| TSMixer                       | supervised (5 seeds)                 | median+hyst | per seed               |          0.049 |    0.085 |  0.108 |      0.02  | 26.57  |       1.134 |
| naive@thr+pit                 | zero-shot                            | median+hyst |                        |          0.835 |    0.019 |  0.024 |      0.597 | 39.98  |       1.135 |
| drift30@thr+pit               | zero-shot                            | median      |                        |          0.298 |    0.077 |  0.082 |      0.202 | 35.917 |       1.136 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+k3   |                        |          0.149 |    0.077 |  0.101 |      0.012 | 34.667 |       1.16  |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.091 |    0.077 |  0.107 |      0.034 | 28.368 |       1.165 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.055 |    0.09  |  0.112 |      0.011 | 27.426 |       1.172 |
| drift30+ew10@thr+pit          | zero-shot                            | median+k3   |                        |          0.161 |    0.096 |  0.102 |      0.02  | 36.085 |       1.183 |
| drift30@thr+pit               | zero-shot                            | median+k3   |                        |          0.165 |    0.096 |  0.104 |      0.024 | 35.447 |       1.206 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.099 |    0.071 |  0.111 |      0.011 | 29.486 |       1.21  |
| drift30@thr                   | zero-shot                            | risk*       | {"p_on": 0.25, "k": 5} |          0.153 |    0.096 |  0.109 |      0.02  | 34.766 |       1.242 |
| Timestral-5M+cov@pit          | zero-shot                            | quantile*   | {"q": 0.3, "k": 5}     |          0.165 |    0.096 |  0.108 |      0.008 | 35.723 |       1.243 |
| drift30+ew10@thr              | zero-shot                            | risk*       | {"p_on": 0.25, "k": 3} |          0.145 |    0.096 |  0.11  |      0.02  | 33.277 |       1.243 |
| Timestral-5M+cov@thr          | zero-shot                            | median+hyst |                        |          0.214 |    0.096 |  0.103 |      0.04  | 37.489 |       1.247 |
| Timestral-5M@thr+pit          | zero-shot                            | median+k3   |                        |          0.177 |    0.096 |  0.108 |      0.016 | 37.872 |       1.256 |
| drift30+ew10@thr+pit          | zero-shot                            | quantile*   | {"q": 0.3, "k": 5}     |          0.149 |    0.096 |  0.111 |      0.02  | 34.17  |       1.257 |
| drift30@thr+pit               | zero-shot                            | risk*       | {"p_on": 0.5, "k": 5}  |          0.137 |    0.096 |  0.113 |      0.02  | 34.043 |       1.274 |
| drift30+ew10@thr              | zero-shot                            | median      |                        |          0.133 |    0.096 |  0.115 |      0.012 | 33.128 |       1.288 |
| drift30+ew10@thr              | zero-shot                            | median+hyst |                        |          0.133 |    0.096 |  0.115 |      0.012 | 33.128 |       1.288 |
| drift30@thr                   | zero-shot                            | median      |                        |          0.21  |    0.096 |  0.107 |      0.125 | 32.809 |       1.289 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | quantile*   | {"q": 0.6, "k": 3}     |          0.141 |    0.096 |  0.115 |      0.008 | 34.66  |       1.296 |
| Timestral-5M@thr              | zero-shot                            | median+hyst |                        |          0.234 |    0.096 |  0.106 |      0.048 | 38.021 |       1.296 |
| drift30+ew10@thr              | zero-shot                            | quantile*   | {"q": 0.3, "k": 2}     |          0.133 |    0.096 |  0.116 |      0.016 | 33.553 |       1.298 |
| drift30+ew10@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.55, "k": 5} |          0.133 |    0.096 |  0.116 |      0.016 | 32.745 |       1.298 |
| drift30@thr+pit               | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.137 |    0.096 |  0.116 |      0.024 | 32.83  |       1.303 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.07  |    0.103 |  0.127 |      0.036 | 27.184 |       1.34  |
| Timestral-5M+cov@thr          | zero-shot                            | median+k3   |                        |          0.133 |    0.096 |  0.121 |      0.008 | 33.681 |       1.345 |
| Timestral-5M@pit              | zero-shot                            | quantile*   | {"q": 0.3, "k": 5}     |          0.153 |    0.115 |  0.119 |      0.004 | 37.717 |       1.346 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+hyst |                        |          0.185 |    0.115 |  0.117 |      0.02  | 37.957 |       1.361 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | quantile*   | {"q": 0.5, "k": 1}     |          0.185 |    0.115 |  0.117 |      0.02  | 37.957 |       1.361 |
| Timestral-5M@thr              | zero-shot                            | median+k3   |                        |          0.141 |    0.096 |  0.122 |      0.012 | 33.872 |       1.363 |
| Timestral-5M@pit              | zero-shot                            | median+hyst |                        |          0.355 |    0.096 |  0.101 |      0.181 | 36.702 |       1.383 |
| Timestral-5M@thr+pit          | zero-shot                            | median      |                        |          0.444 |    0.077 |  0.09  |      0.355 | 37.833 |       1.383 |
| drift30@thr                   | zero-shot                            | quantile*   | {"q": 0.3, "k": 5}     |          0.125 |    0.096 |  0.126 |      0.016 | 32.298 |       1.386 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.078 |    0.083 |  0.131 |      0.024 | 27.252 |       1.394 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | risk*       | {"p_on": 0.7, "k": 1}  |          0.129 |    0.115 |  0.127 |      0.004 | 34.326 |       1.399 |
| naive@pit                     | zero-shot                            | median+hyst |                        |          0.367 |    0.077 |  0.101 |      0.266 | 33.479 |       1.403 |
| LSTM                          | supervised (5 seeds)                 | median      | per seed               |          0.051 |    0.096 |  0.135 |      0.082 | 24.433 |       1.411 |
| drift30@pit                   | zero-shot                            | median+hyst |                        |          0.145 |    0.115 |  0.127 |      0.008 | 33.196 |       1.415 |
| naive@thr+pit                 | zero-shot                            | risk*       | {"p_on": 0.6, "k": 2}  |          0.157 |    0.115 |  0.126 |      0.008 | 36.935 |       1.418 |
| drift30+ew10@thr              | zero-shot                            | median+k3   |                        |          0.117 |    0.096 |  0.131 |      0.008 | 31.128 |       1.425 |
| Timestral-5M@thr              | zero-shot                            | risk*       | {"p_on": 0.6, "k": 2}  |          0.129 |    0.115 |  0.133 |      0.004 | 33.913 |       1.456 |
| Timestral-5M@thr              | zero-shot                            | quantile*   | {"q": 0.6, "k": 2}     |          0.129 |    0.115 |  0.134 |      0.012 | 33.543 |       1.467 |
| drift30@pit                   | zero-shot                            | quantile*   | {"q": 0.3, "k": 2}     |          0.113 |    0.115 |  0.136 |      0.008 | 31.761 |       1.469 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | quantile*   | {"q": 0.7, "k": 1}     |          0.133 |    0.115 |  0.134 |      0.02  | 33.891 |       1.472 |
| Timestral-5M@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.65, "k": 2} |          0.121 |    0.115 |  0.136 |      0.004 | 32.848 |       1.477 |
| drift30@thr                   | zero-shot                            | median+k3   |                        |          0.113 |    0.115 |  0.138 |      0.008 | 31.674 |       1.498 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | risk*       | {"p_on": 0.65, "k": 2} |          0.125 |    0.115 |  0.138 |      0.004 | 32.761 |       1.51  |
| Timestral-5M+cov@thr          | zero-shot                            | risk*       | {"p_on": 0.65, "k": 2} |          0.113 |    0.115 |  0.141 |      0.004 | 32.391 |       1.527 |
| Transformer                   | supervised (5 seeds)                 | median      | per seed               |          0.054 |    0.112 |  0.147 |      0.108 | 24.341 |       1.532 |
| drift30@pit                   | zero-shot                            | risk*       | {"p_on": 0.6, "k": 2}  |          0.105 |    0.115 |  0.144 |      0.016 | 30.348 |       1.549 |
| Timestral-5M@pit              | zero-shot                            | risk*       | {"p_on": 0.35, "k": 5} |          0.129 |    0.135 |  0.146 |      0.012 | 34.044 |       1.592 |
| naive@pit                     | zero-shot                            | quantile*   | {"q": 0.4, "k": 2}     |          0.149 |    0.135 |  0.144 |      0.036 | 34.133 |       1.595 |
| DAST                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.079 |    0.112 |  0.152 |      0.059 | 26.316 |       1.602 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.044 |    0.128 |  0.156 |      0.008 | 25.863 |       1.603 |
| Timestral-5M+cov@thr          | zero-shot                            | median      |                        |          0.306 |    0.115 |  0.129 |      0.218 | 35.37  |       1.617 |
| Timestral-5M+cov@thr          | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.117 |    0.115 |  0.15  |      0.008 | 31.804 |       1.618 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.113 |    0.115 |  0.152 |      0.008 | 31.609 |       1.633 |
| Timestral-5M@thr              | zero-shot                            | median      |                        |          0.339 |    0.115 |  0.13  |      0.246 | 35.348 |       1.661 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+k3   |                        |          0.097 |    0.135 |  0.158 |      0.004 | 32.2   |       1.674 |
| drift30@pit                   | zero-shot                            | median      |                        |          0.21  |    0.135 |  0.148 |      0.129 | 31.489 |       1.703 |
| Timestral-5M+cov@pit          | zero-shot                            | median+k3   |                        |          0.125 |    0.135 |  0.158 |      0.02  | 32.978 |       1.704 |
| TSMixer                       | supervised (5 seeds)                 | median      | per seed               |          0.08  |    0.119 |  0.161 |      0.193 | 23.578 |       1.705 |
| Transformer                   | supervised (5 seeds)                 | median+k3   | per seed               |          0.019 |    0.123 |  0.169 |      0.005 | 23.534 |       1.713 |
| drift30@pit                   | zero-shot                            | median+k3   |                        |          0.097 |    0.135 |  0.162 |      0.004 | 30.489 |       1.722 |
| LSTM                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.031 |    0.127 |  0.17  |      0.013 | 24.238 |       1.732 |
| Timestral-5M+cov              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.117 |    0.135 |  0.163 |      0.016 | 32.044 |       1.753 |
| Timestral-5M+ew10@pit         | zero-shot                            | quantile*   | {"q": 0.6, "k": 1}     |          0.117 |    0.154 |  0.167 |      0.028 | 33.5   |       1.793 |
| Timestral-5M+ew10@pit         | zero-shot                            | median+hyst |                        |          0.165 |    0.154 |  0.162 |      0.04  | 35.273 |       1.794 |
| Timestral-5M+ew10@pit         | zero-shot                            | risk*       | {"p_on": 0.55, "k": 1} |          0.141 |    0.154 |  0.165 |      0.04  | 34.136 |       1.799 |
| Timestral-5M@thr+pit          | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.109 |    0.154 |  0.181 |      0.008 | 31.977 |       1.917 |
| Timestral-5M@pit              | zero-shot                            | median+k3   |                        |          0.105 |    0.154 |  0.188 |      0.016 | 31.409 |       1.981 |
| HistGB                        | supervised (5 seeds)                 | median+hyst | per seed               |          0.058 |    0.138 |  0.193 |      0.033 | 25.175 |       1.994 |
| TSMixer                       | supervised (5 seeds)                 | median+k3   | per seed               |          0.021 |    0.15  |  0.198 |      0.004 | 23.441 |       2.002 |
| Timestral-5M+ew10@pit         | zero-shot                            | median+k3   |                        |          0.077 |    0.173 |  0.197 |      0.004 | 31.419 |       2.048 |
| TCN                           | supervised (5 seeds)                 | median+hyst | per seed               |          0.024 |    0.154 |  0.205 |      0.017 | 23.556 |       2.076 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median      |                        |          0.319 |    0.154 |  0.182 |      0.298 | 31.523 |       2.166 |
| Timestral-5M+cov@pit          | zero-shot                            | median      |                        |          0.552 |    0.135 |  0.161 |      0.536 | 31.444 |       2.212 |
| DAST                          | supervised (5 seeds)                 | median      | per seed               |          0.115 |    0.138 |  0.212 |      0.258 | 22.658 |       2.258 |
| CATT+TCT                      | supervised (5 seeds)                 | median+hyst | per seed               |          0.031 |    0.173 |  0.224 |      0.004 | 24.566 |       2.273 |
| Timestral-5M                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.117 |    0.173 |  0.218 |      0.032 | 30.651 |       2.303 |
| Timestral-5M+cov+ew10         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.085 |    0.192 |  0.225 |      0.024 | 29.5   |       2.337 |
| drift30                       | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.081 |    0.173 |  0.237 |      0.012 | 27.767 |       2.447 |
| DAST                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.031 |    0.177 |  0.243 |      0.011 | 23.288 |       2.461 |
| naive@pit                     | zero-shot                            | median+k3   |                        |          0.089 |    0.212 |  0.243 |      0.012 | 27.854 |       2.523 |
| CATT+TCT                      | supervised (5 seeds)                 | median      | per seed               |          0.046 |    0.196 |  0.255 |      0.056 | 23.693 |       2.602 |
| Timestral-5M+ew10@pit         | zero-shot                            | median      |                        |          0.294 |    0.212 |  0.238 |      0.278 | 31.098 |       2.697 |
| TCN                           | supervised (5 seeds)                 | median      | per seed               |          0.04  |    0.204 |  0.278 |      0.148 | 21.006 |       2.84  |
| HistGB                        | supervised (5 seeds)                 | median      | per seed               |          0.102 |    0.181 |  0.271 |      0.273 | 21.277 |       2.841 |
| Timestral-5M@pit              | zero-shot                            | median      |                        |          0.617 |    0.192 |  0.232 |      0.625 | 30.381 |       2.997 |
| CATT+TCT                      | supervised (5 seeds)                 | median+k3   | per seed               |          0.023 |    0.235 |  0.308 |      0.004 | 22.495 |       3.098 |
| naive@thr+pit                 | zero-shot                            | median      |                        |          1.657 |    0.077 |  0.126 |      1.907 | 28.729 |       3.108 |
| Timestral-5M+ew10             | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.044 |    0.25  |  0.315 |      0.008 | 26.744 |       3.199 |
| HistGB                        | supervised (5 seeds)                 | median+k3   | per seed               |          0.027 |    0.262 |  0.33  |      0.012 | 22.373 |       3.329 |
| Timestral-5M+cov              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.077 |    0.269 |  0.327 |      0.032 | 27.974 |       3.349 |
| Timestral-5M                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.06  |    0.288 |  0.331 |      0.02  | 27.486 |       3.37  |
| TCN                           | supervised (5 seeds)                 | median+k3   | per seed               |          0.017 |    0.265 |  0.341 |      0.006 | 20.747 |       3.423 |
| Ridge                         | supervised (5 seeds)                 | median+hyst | per seed               |          0.024 |    0.269 |  0.343 |      0.008 | 21.474 |       3.458 |
| naive                         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.133 |    0.288 |  0.353 |      0.121 | 24.73  |       3.674 |
| Timestral-5M+cov+ew10         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.028 |    0.327 |  0.387 |      0.012 | 25.486 |       3.904 |
| drift30+ew10@pit              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.032 |    0.346 |  0.406 |      0.004 | 25.735 |       4.09  |
| drift30+ew10@pit              | zero-shot                            | median      |                        |          0.028 |    0.346 |  0.41  |      0.004 | 25.235 |       4.125 |
| drift30+ew10@pit              | zero-shot                            | median+hyst |                        |          0.028 |    0.346 |  0.41  |      0.004 | 25.235 |       4.125 |
| drift30+ew10@pit              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.028 |    0.346 |  0.41  |      0.004 | 25.235 |       4.125 |
| naive@pit                     | zero-shot                            | median      |                        |          0.778 |    0.25  |  0.323 |      1.161 | 23.872 |       4.125 |
| Ridge                         | supervised (5 seeds)                 | median+k3   | per seed               |          0.016 |    0.308 |  0.425 |      0     | 19.139 |       4.266 |
| drift30+ew10                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.024 |    0.404 |  0.44  |      0.004 | 25.677 |       4.428 |
| Ridge                         | supervised (5 seeds)                 | median      | per seed               |          0.036 |    0.346 |  0.446 |      0.081 | 18.882 |       4.506 |
| drift30+ew10@pit              | zero-shot                            | median+k3   |                        |          0.024 |    0.404 |  0.453 |      0.004 | 24.806 |       4.553 |
| naive@thr                     | zero-shot                            | median+hyst |                        |          0.101 |    0.365 |  0.451 |      0.161 | 21.242 |       4.627 |
| drift30                       | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.032 |    0.423 |  0.467 |      0.012 | 25.333 |       4.707 |
| Timestral-5M+ew10             | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.016 |    0.423 |  0.48  |      0.012 | 23.1   |       4.815 |
| Timestral-5M+cov              | zero-shot                            | median+hyst |                        |          0.016 |    0.442 |  0.487 |      0.02  | 23.793 |       4.884 |
| hi-direct                     | zero-shot                            | median+hyst |                        |          0.069 |    0.423 |  0.491 |      0.069 | 22.433 |       4.989 |
| drift30+ew10                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.02  |    0.462 |  0.503 |      0.004 | 24.286 |       5.049 |
| Timestral-5M                  | zero-shot                            | median+hyst |                        |          0.016 |    0.462 |  0.507 |      0.016 | 23.286 |       5.085 |
| drift30+ew10                  | zero-shot                            | median+hyst |                        |          0.02  |    0.462 |  0.51  |      0.004 | 23.536 |       5.117 |
| drift30                       | zero-shot                            | median+hyst |                        |          0.024 |    0.481 |  0.521 |      0.008 | 23.556 |       5.237 |
| drift30+ew10                  | zero-shot                            | median      |                        |          0.02  |    0.481 |  0.529 |      0.004 | 23.074 |       5.309 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+hyst |                        |          0.008 |    0.481 |  0.536 |      0.008 | 21.815 |       5.365 |
| Timestral-5M                  | zero-shot                            | median      |                        |          0.024 |    0.481 |  0.536 |      0.077 | 21.074 |       5.388 |
| drift30                       | zero-shot                            | median      |                        |          0.028 |    0.5   |  0.546 |      0.04  | 21.731 |       5.494 |
| drift30+ew10                  | zero-shot                            | median+k3   |                        |          0.012 |    0.5   |  0.554 |      0     | 22.346 |       5.551 |
| Timestral-5M+cov              | zero-shot                            | median      |                        |          0.028 |    0.5   |  0.552 |      0.093 | 21.731 |       5.557 |
| drift30                       | zero-shot                            | median+k3   |                        |          0.012 |    0.5   |  0.56  |      0     | 21.308 |       5.608 |
| Timestral-5M+cov+ew10         | zero-shot                            | median      |                        |          0.016 |    0.5   |  0.565 |      0.04  | 20.769 |       5.674 |
| Timestral-5M+cov              | zero-shot                            | median+k3   |                        |          0.012 |    0.519 |  0.567 |      0.004 | 21.68  |       5.686 |
| Timestral-5M                  | zero-shot                            | median+k3   |                        |          0.008 |    0.519 |  0.581 |      0.004 | 20.72  |       5.816 |
| Timestral-5M+ew10             | zero-shot                            | median+hyst |                        |          0.008 |    0.538 |  0.596 |      0.004 | 21.042 |       5.97  |
| naive@thr                     | zero-shot                            | median      |                        |          0.141 |    0.462 |  0.586 |      0.371 | 17.107 |       6.034 |
| naive@thr                     | zero-shot                            | median+k3   |                        |          0.012 |    0.538 |  0.627 |      0.004 | 19.042 |       6.282 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+k3   |                        |          0.008 |    0.596 |  0.629 |      0.004 | 21.667 |       6.297 |
| Timestral-5M+ew10             | zero-shot                            | median      |                        |          0.02  |    0.577 |  0.648 |      0.052 | 19     |       6.506 |
| Timestral-5M+ew10             | zero-shot                            | median+k3   |                        |          0.008 |    0.615 |  0.659 |      0     | 20.25  |       6.595 |
| hi-direct                     | zero-shot                            | median      |                        |          0.105 |    0.558 |  0.653 |      0.315 | 17.174 |       6.665 |
| hi-direct                     | zero-shot                            | median+k3   |                        |          0.012 |    0.615 |  0.671 |      0.004 | 19.75  |       6.724 |
| naive                         | zero-shot                            | median+hyst |                        |          0.008 |    0.923 |  0.942 |      0.004 | 15.75  |       9.432 |
| naive                         | zero-shot                            | median+k3   |                        |          0.008 |    0.962 |  0.978 |      0     | 11.5   |       9.787 |
| naive                         | zero-shot                            | median      |                        |          0.016 |    0.962 |  0.978 |      0.028 | 11.5   |       9.798 |

## PHM08

| model                         | family                               | rule        | params                 |   false_alarms |   missed |   late |   realarms |   lead |   objective |
|:------------------------------|:-------------------------------------|:------------|:-----------------------|---------------:|---------:|-------:|-----------:|-------:|------------:|
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.194 |    0     |  0.005 |      0.078 | 31.605 |       0.248 |
| TSMixer                       | supervised (5 seeds)                 | median+k3   | per seed               |          0.126 |    0     |  0.013 |      0.033 | 29.414 |       0.259 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.217 |    0     |  0.005 |      0.047 | 32.837 |       0.268 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.256 |    0     |  0.004 |      0.016 | 34.845 |       0.296 |
| Timestral-5M+ew10@pit         | zero-shot                            | median+k3   |                        |          0.233 |    0     |  0.007 |      0     | 35.442 |       0.302 |
| TSMixer                       | supervised (5 seeds)                 | median+hyst | per seed               |          0.288 |    0     |  0.002 |      0.102 | 33.712 |       0.32  |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.264 |    0     |  0.006 |      0     | 34.558 |       0.326 |
| LSTM                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.149 |    0     |  0.018 |      0.023 | 28.27  |       0.33  |
| Timestral-5M+ew10@pit         | zero-shot                            | risk*       | {"p_on": 0.65, "k": 3} |          0.163 |    0     |  0.019 |      0.023 | 33     |       0.351 |
| drift30@thr                   | zero-shot                            | risk*       | {"p_on": 0.8, "k": 2}  |          0.302 |    0     |  0.007 |      0     | 34.907 |       0.372 |
| LSTM                          | supervised (5 seeds)                 | median      | per seed               |          0.158 |    0     |  0.02  |      0.14  | 27.479 |       0.377 |
| TCN                           | supervised (5 seeds)                 | median+hyst | per seed               |          0.186 |    0     |  0.021 |      0.042 | 30.009 |       0.402 |
| Timestral-5M+ew10@pit         | zero-shot                            | quantile*   | {"q": 0.5, "k": 2}     |          0.372 |    0     |  0.003 |      0.023 | 37.791 |       0.409 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.248 |    0     |  0.017 |      0.031 | 33.364 |       0.426 |
| drift30@thr+pit               | zero-shot                            | quantile*   | {"q": 0.6, "k": 2}     |          0.442 |    0     |  0     |      0     | 38.558 |       0.442 |
| Timestral-5M+cov@pit          | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.279 |    0     |  0.016 |      0     | 34.791 |       0.442 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | risk*       | {"p_on": 0.55, "k": 3} |          0.395 |    0     |  0.005 |      0.023 | 36.674 |       0.444 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | quantile*   | {"q": 0.4, "k": 5}     |          0.395 |    0     |  0.006 |      0     | 38.581 |       0.453 |
| drift30@pit                   | zero-shot                            | median+hyst |                        |          0.419 |    0     |  0.003 |      0     | 37.116 |       0.453 |
| Timestral-5M@thr              | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.465 |    0     |  0     |      0     | 39.209 |       0.465 |
| drift30@thr+pit               | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.302 |    0     |  0.016 |      0     | 34.558 |       0.465 |
| CATT+TCT                      | supervised (5 seeds)                 | median+hyst | per seed               |          0.177 |    0     |  0.029 |      0     | 29.912 |       0.467 |
| drift30+ew10@thr              | zero-shot                            | median+k3   |                        |          0.465 |    0     |  0     |      0.023 | 38.767 |       0.467 |
| Timestral-5M+cov@pit          | zero-shot                            | quantile*   | {"q": 0.7, "k": 2}     |          0.302 |    0     |  0.016 |      0.093 | 33.302 |       0.474 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.264 |    0     |  0.021 |      0.062 | 33.023 |       0.475 |
| drift30@pit                   | zero-shot                            | median+k3   |                        |          0.279 |    0     |  0.02  |      0     | 34.093 |       0.477 |
| drift30@pit                   | zero-shot                            | quantile*   | {"q": 0.3, "k": 3}     |          0.279 |    0     |  0.02  |      0     | 34.093 |       0.477 |
| Timestral-5M@thr+pit          | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.488 |    0     |  0     |      0     | 39.395 |       0.488 |
| Timestral-5M+cov              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.326 |    0     |  0.015 |      0.116 | 33.512 |       0.488 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.419 |    0     |  0.007 |      0.023 | 37.62  |       0.491 |
| drift30@thr                   | zero-shot                            | median+k3   |                        |          0.488 |    0     |  0     |      0.047 | 38.558 |       0.493 |
| DAST                          | supervised (5 seeds)                 | median+hyst | per seed               |          0.326 |    0     |  0.015 |      0.233 | 31.572 |       0.498 |
| naive@thr                     | zero-shot                            | risk*       | {"p_on": 0.45, "k": 1} |          0.465 |    0     |  0.003 |      0     | 40.86  |       0.5   |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.357 |    0     |  0.014 |      0.085 | 34.938 |       0.501 |
| Transformer                   | supervised (5 seeds)                 | median+hyst | per seed               |          0.153 |    0     |  0.035 |      0.047 | 28.209 |       0.507 |
| LSTM                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.102 |    0     |  0.042 |      0.009 | 26.056 |       0.52  |
| naive                         | zero-shot                            | risk*       | {"p_on": 0.15, "k": 5} |          0.512 |    0     |  0.001 |      0     | 43.256 |       0.523 |
| naive@pit                     | zero-shot                            | risk*       | {"p_on": 0.15, "k": 5} |          0.512 |    0     |  0.001 |      0     | 43.628 |       0.523 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | risk*       | {"p_on": 0.7, "k": 1}  |          0.512 |    0     |  0.002 |      0     | 39.907 |       0.535 |
| drift30+ew10@thr              | zero-shot                            | quantile*   | {"q": 0.5, "k": 1}     |          0.535 |    0     |  0     |      0.023 | 40.767 |       0.537 |
| drift30+ew10@thr              | zero-shot                            | median+hyst |                        |          0.535 |    0     |  0     |      0.023 | 40.767 |       0.537 |
| drift30+ew10@thr              | zero-shot                            | median      |                        |          0.535 |    0     |  0     |      0.047 | 40.581 |       0.54  |
| Timestral-5M+cov@pit          | zero-shot                            | median+k3   |                        |          0.395 |    0     |  0.014 |      0.047 | 36.814 |       0.54  |
| drift30@thr                   | zero-shot                            | quantile*   | {"q": 0.4, "k": 3}     |          0.535 |    0     |  0     |      0.07  | 39.651 |       0.542 |
| naive@pit                     | zero-shot                            | median+k3   |                        |          0.186 |    0     |  0.036 |      0     | 32.256 |       0.547 |
| Timestral-5M@pit              | zero-shot                            | median+k3   |                        |          0.349 |    0     |  0.019 |      0.116 | 35.233 |       0.547 |
| CATT+TCT                      | supervised (5 seeds)                 | median      | per seed               |          0.223 |    0     |  0.031 |      0.186 | 28.967 |       0.553 |
| Timestral-5M@pit              | zero-shot                            | risk*       | {"p_on": 0.7, "k": 2}  |          0.279 |    0     |  0.027 |      0.07  | 33.977 |       0.553 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.558 |    0     |  0     |      0     | 42.395 |       0.558 |
| drift30@pit                   | zero-shot                            | risk*       | {"p_on": 0.6, "k": 3}  |          0.256 |    0     |  0.03  |      0.023 | 32.674 |       0.56  |
| drift30+ew10@thr              | zero-shot                            | risk*       | {"p_on": 0.3, "k": 2}  |          0.558 |    0     |  0     |      0.023 | 41.093 |       0.56  |
| drift30@thr+pit               | zero-shot                            | median+k3   |                        |          0.558 |    0     |  0     |      0.047 | 41.419 |       0.563 |
| Timestral-5M+cov+ew10         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.186 |    0     |  0.037 |      0.093 | 30.884 |       0.567 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+k3   |                        |          0.535 |    0     |  0.003 |      0     | 39.07  |       0.57  |
| Timestral-5M+cov@thr+pit      | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.581 |    0     |  0     |      0     | 42.023 |       0.581 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | risk*       | {"p_on": 0.6, "k": 5}  |          0.581 |    0     |  0     |      0     | 42.209 |       0.581 |
| naive@thr+pit                 | zero-shot                            | risk*       | {"p_on": 0.7, "k": 1}  |          0.581 |    0     |  0     |      0.047 | 44.814 |       0.586 |
| drift30                       | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.209 |    0     |  0.037 |      0.07  | 29.767 |       0.588 |
| Timestral-5M@thr              | zero-shot                            | risk*       | {"p_on": 0.65, "k": 1} |          0.605 |    0     |  0     |      0     | 43.116 |       0.605 |
| Timestral-5M+cov@thr          | zero-shot                            | quantile*   | {"q": 0.5, "k": 5}     |          0.605 |    0     |  0     |      0     | 42.767 |       0.605 |
| Timestral-5M+cov@thr          | zero-shot                            | risk*       | {"p_on": 0.5, "k": 5}  |          0.605 |    0     |  0     |      0     | 42.907 |       0.605 |
| Timestral-5M+ew10@thr         | zero-shot                            | risk*       | {"p_on": 0.6, "k": 3}  |          0.605 |    0     |  0     |      0     | 42.767 |       0.605 |
| Timestral-5M@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.65, "k": 1} |          0.605 |    0     |  0     |      0     | 43.093 |       0.605 |
| naive@thr+pit                 | zero-shot                            | median+k3   |                        |          0.605 |    0     |  0     |      0.023 | 41.651 |       0.607 |
| naive@thr+pit                 | zero-shot                            | quantile*   | {"q": 0.5, "k": 3}     |          0.605 |    0     |  0     |      0.023 | 41.651 |       0.607 |
| drift30@thr                   | zero-shot                            | median+hyst |                        |          0.605 |    0     |  0     |      0.07  | 41.07  |       0.612 |
| HistGB                        | supervised (5 seeds)                 | median+hyst | per seed               |          0.265 |    0     |  0.034 |      0.14  | 31.726 |       0.616 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | risk*       | {"p_on": 0.6, "k": 5}  |          0.628 |    0     |  0     |      0     | 43.326 |       0.628 |
| Timestral-5M@thr              | zero-shot                            | median+k3   |                        |          0.628 |    0     |  0     |      0     | 43.07  |       0.628 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | quantile*   | {"q": 0.6, "k": 5}     |          0.628 |    0     |  0     |      0     | 43.209 |       0.628 |
| drift30+ew10@thr+pit          | zero-shot                            | quantile*   | {"q": 0.5, "k": 2}     |          0.628 |    0     |  0     |      0.047 | 43.233 |       0.633 |
| drift30+ew10@thr+pit          | zero-shot                            | median+k3   |                        |          0.628 |    0     |  0     |      0.047 | 42.233 |       0.633 |
| Timestral-5M@pit              | zero-shot                            | quantile*   | {"q": 0.6, "k": 2}     |          0.488 |    0     |  0.014 |      0.163 | 37.093 |       0.644 |
| CATT+TCT                      | supervised (5 seeds)                 | median+k3   | per seed               |          0.126 |    0     |  0.052 |      0     | 27.577 |       0.647 |
| Timestral-5M+cov@thr          | zero-shot                            | median+k3   |                        |          0.651 |    0     |  0     |      0     | 45     |       0.651 |
| Timestral-5M+ew10@thr         | zero-shot                            | quantile*   | {"q": 0.4, "k": 5}     |          0.651 |    0     |  0     |      0     | 43.977 |       0.651 |
| naive@pit                     | zero-shot                            | quantile*   | {"q": 0.3, "k": 3}     |          0.512 |    0     |  0.014 |      0.023 | 40.093 |       0.653 |
| Transformer                   | supervised (5 seeds)                 | median      | per seed               |          0.195 |    0     |  0.044 |      0.367 | 26.656 |       0.672 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+hyst |                        |          0.674 |    0     |  0     |      0     | 47.163 |       0.674 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | quantile*   | {"q": 0.4, "k": 5}     |          0.674 |    0     |  0     |      0     | 43.535 |       0.674 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+k3   |                        |          0.674 |    0     |  0     |      0     | 44.023 |       0.674 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | risk*       | {"p_on": 0.55, "k": 3} |          0.674 |    0     |  0     |      0     | 43.512 |       0.674 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+hyst |                        |          0.674 |    0     |  0     |      0     | 47.581 |       0.674 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+k3   |                        |          0.674 |    0     |  0     |      0     | 44.953 |       0.674 |
| naive@thr                     | zero-shot                            | quantile*   | {"q": 0.3, "k": 5}     |          0.674 |    0     |  0     |      0.023 | 50.349 |       0.677 |
| drift30+ew10@thr+pit          | zero-shot                            | median+hyst |                        |          0.674 |    0     |  0     |      0.047 | 44.349 |       0.679 |
| drift30+ew10@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.1, "k": 3}  |          0.674 |    0     |  0     |      0.07  | 43.884 |       0.681 |
| Timestral-5M+ew10@pit         | zero-shot                            | median+hyst |                        |          0.651 |    0     |  0.002 |      0.116 | 40.814 |       0.686 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+k3   |                        |          0.698 |    0     |  0     |      0     | 50.442 |       0.698 |
| Timestral-5M@thr+pit          | zero-shot                            | median+k3   |                        |          0.698 |    0     |  0     |      0     | 48.233 |       0.698 |
| DAST                          | supervised (5 seeds)                 | median+k3   | per seed               |          0.144 |    0     |  0.055 |      0.033 | 27.112 |       0.699 |
| drift30+ew10@thr+pit          | zero-shot                            | median      |                        |          0.698 |    0     |  0     |      0.07  | 44.233 |       0.705 |
| drift30@thr+pit               | zero-shot                            | median+hyst |                        |          0.698 |    0     |  0     |      0.093 | 44.116 |       0.707 |
| drift30@thr                   | zero-shot                            | median      |                        |          0.674 |    0     |  0     |      0.419 | 39.023 |       0.716 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+k3   |                        |          0.721 |    0     |  0     |      0     | 50.047 |       0.721 |
| Timestral-5M+ew10             | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.093 |    0     |  0.063 |      0.07  | 28.023 |       0.728 |
| Timestral-5M                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          0.326 |    0     |  0.038 |      0.233 | 32.023 |       0.733 |
| TCN                           | supervised (5 seeds)                 | median+k3   | per seed               |          0.088 |    0     |  0.065 |      0.005 | 25.986 |       0.742 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+k3   |                        |          0.744 |    0     |  0     |      0     | 50.326 |       0.744 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+hyst |                        |          0.744 |    0     |  0     |      0.023 | 44.605 |       0.747 |
| Timestral-5M+cov@thr          | zero-shot                            | median+hyst |                        |          0.767 |    0     |  0     |      0.023 | 48.465 |       0.77  |
| Timestral-5M@thr              | zero-shot                            | median+hyst |                        |          0.767 |    0     |  0     |      0.07  | 46.93  |       0.774 |
| drift30@pit                   | zero-shot                            | median      |                        |          0.465 |    0     |  0.027 |      0.419 | 34.581 |       0.774 |
| Transformer                   | supervised (5 seeds)                 | median+k3   | per seed               |          0.102 |    0     |  0.068 |      0.019 | 25.572 |       0.786 |
| TSMixer                       | supervised (5 seeds)                 | median      | per seed               |          0.53  |    0     |  0.012 |      1.437 | 27.609 |       0.797 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+hyst |                        |          0.837 |    0     |  0     |      0.023 | 53.953 |       0.84  |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+hyst |                        |          0.86  |    0     |  0     |      0.047 | 54.047 |       0.865 |
| Ridge                         | supervised (5 seeds)                 | median+hyst | per seed               |          0.023 |    0     |  0.088 |      0.093 | 21.023 |       0.916 |
| TCN                           | supervised (5 seeds)                 | median      | per seed               |          0.386 |    0     |  0.043 |      1     | 26.674 |       0.919 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+hyst |                        |          0.93  |    0     |  0     |      0.07  | 55.116 |       0.937 |
| HistGB                        | supervised (5 seeds)                 | median+k3   | per seed               |          0.13  |    0     |  0.082 |      0.014 | 27.223 |       0.948 |
| drift30@thr+pit               | zero-shot                            | median      |                        |          0.907 |    0     |  0     |      0.535 | 42.535 |       0.96  |
| Timestral-5M+ew10@thr         | zero-shot                            | median      |                        |          0.93  |    0     |  0     |      0.349 | 46.14  |       0.965 |
| Timestral-5M@thr+pit          | zero-shot                            | median+hyst |                        |          0.953 |    0     |  0     |      0.14  | 52.581 |       0.967 |
| naive@pit                     | zero-shot                            | median+hyst |                        |          0.86  |    0     |  0.005 |      0.605 | 39.744 |       0.967 |
| drift30+ew10@pit              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.116 |    0     |  0.085 |      0.047 | 25.07  |       0.97  |
| drift30+ew10@pit              | zero-shot                            | median+hyst |                        |          0.093 |    0     |  0.088 |      0     | 25.116 |       0.977 |
| drift30+ew10@pit              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.093 |    0     |  0.088 |      0     | 25.116 |       0.977 |
| drift30+ew10@pit              | zero-shot                            | median      |                        |          0.093 |    0     |  0.088 |      0.093 | 24.581 |       0.986 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median      |                        |          0.953 |    0     |  0     |      0.349 | 45.767 |       0.988 |
| Timestral-5M+cov@pit          | zero-shot                            | median+hyst |                        |          1.023 |    0     |  0     |      0.395 | 43.256 |       1.063 |
| DAST                          | supervised (5 seeds)                 | median      | per seed               |          0.516 |    0     |  0.042 |      1.395 | 26.47  |       1.074 |
| Timestral-5M+cov@thr          | zero-shot                            | median      |                        |          1.07  |    0     |  0     |      0.512 | 46.302 |       1.121 |
| drift30+ew10                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.093 |    0     |  0.103 |      0     | 23.837 |       1.128 |
| drift30                       | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.093 |    0     |  0.103 |      0.047 | 24.047 |       1.133 |
| Timestral-5M                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.14  |    0     |  0.1   |      0.116 | 25.791 |       1.151 |
| Timestral-5M+cov              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.163 |    0     |  0.1   |      0.209 | 26.279 |       1.184 |
| naive@thr                     | zero-shot                            | median+hyst |                        |          0.465 |    0     |  0.066 |      0.953 | 26.791 |       1.223 |
| naive                         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.233 |    0     |  0.097 |      0.605 | 24.674 |       1.258 |
| drift30+ew10@pit              | zero-shot                            | median+k3   |                        |          0.093 |    0     |  0.128 |      0     | 22.837 |       1.372 |
| Timestral-5M+ew10@pit         | zero-shot                            | median      |                        |          1.116 |    0     |  0.013 |      1.512 | 33.721 |       1.395 |
| Timestral-5M+cov+ew10         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.07  |    0     |  0.133 |      0.023 | 23.488 |       1.398 |
| Timestral-5M@pit              | zero-shot                            | median+hyst |                        |          1.302 |    0     |  0.002 |      0.767 | 42.116 |       1.402 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median      |                        |          1.279 |    0     |  0.001 |      1.279 | 38     |       1.419 |
| hi-direct                     | zero-shot                            | median+hyst |                        |          0.07  |    0     |  0.135 |      0.163 | 22.279 |       1.435 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median      |                        |          1.372 |    0     |  0     |      0.628 | 51.442 |       1.435 |
| Timestral-5M@thr              | zero-shot                            | median      |                        |          1.349 |    0     |  0     |      0.907 | 43.512 |       1.44  |
| naive@thr                     | zero-shot                            | median+k3   |                        |          0.07  |    0.023 |  0.137 |      0.07  | 21.952 |       1.449 |
| drift30+ew10                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.093 |    0     |  0.14  |      0     | 22.14  |       1.488 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median      |                        |          1.442 |    0     |  0     |      0.698 | 51.488 |       1.512 |
| Timestral-5M+ew10             | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.023 |    0     |  0.153 |      0.023 | 21.605 |       1.56  |
| drift30                       | zero-shot                            | median+hyst |                        |          0.023 |    0.023 |  0.155 |      0     | 22.048 |       1.57  |
| Timestral-5M@thr+pit          | zero-shot                            | median      |                        |          1.488 |    0     |  0     |      0.884 | 49.14  |       1.577 |
| Ridge                         | supervised (5 seeds)                 | median      | per seed               |          0.023 |    0.023 |  0.156 |      0.814 | 18.81  |       1.663 |
| HistGB                        | supervised (5 seeds)                 | median      | per seed               |          0.553 |    0     |  0.095 |      1.66  | 24.87  |       1.668 |
| drift30+ew10                  | zero-shot                            | median+hyst |                        |          0.047 |    0.023 |  0.174 |      0     | 21.333 |       1.791 |
| drift30+ew10                  | zero-shot                            | median      |                        |          0.047 |    0.023 |  0.174 |      0.023 | 21.238 |       1.793 |
| Timestral-5M                  | zero-shot                            | median+hyst |                        |          0.023 |    0.023 |  0.179 |      0.023 | 20.762 |       1.816 |
| Timestral-5M+cov              | zero-shot                            | median+hyst |                        |          0.023 |    0.023 |  0.179 |      0.023 | 21.095 |       1.816 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median      |                        |          1.744 |    0     |  0     |      1.14  | 51.116 |       1.858 |
| Ridge                         | supervised (5 seeds)                 | median+k3   | per seed               |          0     |    0.023 |  0.188 |      0.023 | 17.714 |       1.886 |
| Timestral-5M+cov@pit          | zero-shot                            | median      |                        |          1.605 |    0     |  0.009 |      2.186 | 34.209 |       1.916 |
| drift30                       | zero-shot                            | median      |                        |          0.023 |    0.023 |  0.187 |      0.326 | 20.167 |       1.928 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+hyst |                        |          0     |    0     |  0.199 |      0     | 19.535 |       1.988 |
| naive@thr+pit                 | zero-shot                            | median+hyst |                        |          1.977 |    0     |  0     |      1.465 | 49     |       2.123 |
| Timestral-5M+ew10             | zero-shot                            | median+hyst |                        |          0     |    0     |  0.213 |      0     | 18.186 |       2.128 |
| Timestral-5M+cov+ew10         | zero-shot                            | median      |                        |          0     |    0     |  0.217 |      0.326 | 18.349 |       2.207 |
| drift30                       | zero-shot                            | median+k3   |                        |          0     |    0.023 |  0.223 |      0     | 19.095 |       2.233 |
| drift30+ew10                  | zero-shot                            | median+k3   |                        |          0     |    0.023 |  0.226 |      0     | 19.333 |       2.256 |
| Timestral-5M                  | zero-shot                            | median      |                        |          0.023 |    0.023 |  0.228 |      0.558 | 18.595 |       2.358 |
| Timestral-5M+cov              | zero-shot                            | median      |                        |          0.023 |    0.047 |  0.233 |      0.581 | 19.146 |       2.407 |
| Timestral-5M+ew10             | zero-shot                            | median      |                        |          0     |    0     |  0.249 |      0.326 | 16.977 |       2.521 |
| Timestral-5M                  | zero-shot                            | median+k3   |                        |          0     |    0.023 |  0.259 |      0     | 17.333 |       2.593 |
| Timestral-5M+cov              | zero-shot                            | median+k3   |                        |          0     |    0.047 |  0.263 |      0     | 17.927 |       2.628 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+k3   |                        |          0     |    0.023 |  0.267 |      0     | 17.024 |       2.674 |
| Timestral-5M@pit              | zero-shot                            | median      |                        |          2.093 |    0     |  0.034 |      2.628 | 32.279 |       2.693 |
| naive@pit                     | zero-shot                            | median      |                        |          1.791 |    0     |  0.071 |      3.907 | 27.512 |       2.891 |
| Timestral-5M+ew10             | zero-shot                            | median+k3   |                        |          0     |    0.047 |  0.293 |      0     | 16.317 |       2.93  |
| naive@thr                     | zero-shot                            | median      |                        |          0.721 |    0     |  0.202 |      3.279 | 19.953 |       3.072 |
| hi-direct                     | zero-shot                            | median+k3   |                        |          0     |    0.023 |  0.349 |      0.023 | 14.881 |       3.491 |
| hi-direct                     | zero-shot                            | median      |                        |          0.116 |    0     |  0.378 |      2.605 | 13.395 |       4.156 |
| naive@thr+pit                 | zero-shot                            | median      |                        |          4.209 |    0     |  0.014 |      5.023 | 36.535 |       4.851 |
| naive                         | zero-shot                            | median+hyst |                        |          0     |    0.256 |  0.66  |      0.233 |  9.25  |       6.628 |
| naive                         | zero-shot                            | median      |                        |          0     |    0.349 |  0.795 |      1.233 |  6.286 |       8.077 |
| naive                         | zero-shot                            | median+k3   |                        |          0     |    0.488 |  0.809 |      0     |  7.455 |       8.093 |

## SCANIA

| model                         | family                               | rule        | params                 |   false_alarms |   missed |   late |   realarms |    lead |   objective |
|:------------------------------|:-------------------------------------|:------------|:-----------------------|---------------:|---------:|-------:|-----------:|--------:|------------:|
| naive@pit                     | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.834 |    0.062 |  0.081 |      0     |  83.423 |       1.643 |
| naive@thr+pit                 | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.865 |    0.065 |  0.082 |      0.016 |  84.671 |       1.687 |
| naive                         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.769 |    0.094 |  0.115 |      0     |  79.578 |       1.92  |
| Timestral-5M+ew10@pit         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          1.102 |    0.069 |  0.082 |      0.18  |  86.741 |       1.943 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          1.157 |    0.089 |  0.108 |      0.268 |  84.045 |       2.261 |
| Timestral-5M@pit              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          1.288 |    0.074 |  0.096 |      0.415 |  83.142 |       2.288 |
| Timestral-5M+cov@pit          | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          1.324 |    0.08  |  0.111 |      0.446 |  82.089 |       2.482 |
| hi-direct                     | zero-shot                            | median+hyst |                        |          0.694 |    0.141 |  0.18  |      0.002 |  73.38  |       2.49  |
| hi-direct                     | zero-shot                            | median      |                        |          0.727 |    0.141 |  0.182 |      0.06  |  71.276 |       2.556 |
| drift30@pit                   | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.973 |    0.141 |  0.167 |      0.16  |  80.968 |       2.663 |
| drift30+ew10@pit              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.765 |    0.161 |  0.199 |      0.053 |  75.255 |       2.765 |
| hi-direct                     | zero-shot                            | median+k3   |                        |          0.65  |    0.179 |  0.219 |      0     |  70.649 |       2.839 |
| drift30                       | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.878 |    0.188 |  0.22  |      0.118 |  79.634 |       3.09  |
| drift30+ew10                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.703 |    0.199 |  0.246 |      0.042 |  73.105 |       3.163 |
| drift30                       | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.747 |    0.243 |  0.269 |      0.064 |  77.566 |       3.445 |
| naive@thr                     | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.605 |    0.257 |  0.286 |      0     |  75.578 |       3.468 |
| drift30+ew10                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.639 |    0.248 |  0.291 |      0.027 |  72.577 |       3.555 |
| naive@pit                     | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.588 |    0.27  |  0.297 |      0.007 |  73.17  |       3.558 |
| naive@thr+pit                 | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.579 |    0.279 |  0.309 |      0     |  74.469 |       3.669 |
| drift30+ew10                  | zero-shot                            | median+hyst |                        |          0.596 |    0.275 |  0.317 |      0.024 |  70.988 |       3.771 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.494 |    0.275 |  0.33  |      0     |  62.599 |       3.798 |
| drift30                       | zero-shot                            | median+hyst |                        |          0.703 |    0.27  |  0.311 |      0.058 |  75.424 |       3.823 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.489 |    0.289 |  0.341 |      0.001 |  62.625 |       3.899 |
| drift30+ew10                  | zero-shot                            | median      |                        |          0.625 |    0.286 |  0.329 |      0.062 |  70.128 |       3.923 |
| naive                         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.519 |    0.31  |  0.346 |      0     |  69.745 |       3.98  |
| drift30                       | zero-shot                            | median      |                        |          0.807 |    0.281 |  0.32  |      0.18  |  75.073 |       4.027 |
| drift30                       | zero-shot                            | median+k3   |                        |          0.623 |    0.312 |  0.348 |      0.035 |  73.655 |       4.107 |
| drift30+ew10                  | zero-shot                            | median+k3   |                        |          0.541 |    0.312 |  0.357 |      0.009 |  69.202 |       4.116 |
| Timestral-5M@thr+pit          | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          1.2   |    0.263 |  0.289 |      0.328 |  77.274 |       4.118 |
| Timestral-5M+ew10             | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.836 |    0.29  |  0.333 |      0.175 |  71.937 |       4.187 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | risk*       | {"p_on": 0.25, "k": 1} |          1.424 |    0.241 |  0.271 |      0.596 |  75.935 |       4.191 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.471 |    0.314 |  0.373 |      0.001 |  61.748 |       4.197 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          1.169 |    0.279 |  0.304 |      0.282 |  77.902 |       4.237 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          1.171 |    0.283 |  0.306 |      0.297 |  77.809 |       4.258 |
| drift30@pit                   | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.585 |    0.339 |  0.37  |      0.024 |  74.87  |       4.288 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          1.091 |    0.297 |  0.321 |      0.228 |  76.182 |       4.321 |
| drift30+ew10@pit              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.51  |    0.348 |  0.385 |      0.013 |  69.316 |       4.364 |
| Timestral-5M+cov+ew10         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.847 |    0.308 |  0.354 |      0.188 |  69.735 |       4.41  |
| Timestral-5M@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.3, "k": 1}  |          1.282 |    0.279 |  0.308 |      0.441 |  74.146 |       4.411 |
| Timestral-5M@pit              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.836 |    0.321 |  0.363 |      0.186 |  72.183 |       4.483 |
| Timestral-5M+cov@pit          | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.971 |    0.312 |  0.352 |      0.251 |  72.901 |       4.519 |
| Timestral-5M                  | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.863 |    0.321 |  0.364 |      0.197 |  72.135 |       4.52  |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | risk*       | {"p_on": 0.1, "k": 2}  |          1.341 |    0.272 |  0.319 |      0.534 |  71.083 |       4.588 |
| Timestral-5M+cov              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.911 |    0.324 |  0.365 |      0.233 |  71.166 |       4.59  |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | risk*       | per seed               |          0.426 |    0.367 |  0.418 |      0     |  61.323 |       4.607 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.716 |    0.344 |  0.393 |      0.126 |  67.922 |       4.664 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | risk*       | {"p_on": 0.3, "k": 1}  |          1.268 |    0.306 |  0.34  |      0.419 |  74.087 |       4.708 |
| Timestral-5M+ew10@pit         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.627 |    0.364 |  0.408 |      0.091 |  68.648 |       4.721 |
| naive@pit                     | zero-shot                            | median+hyst |                        |          0.437 |    0.402 |  0.447 |      0.009 |  63.229 |       4.906 |
| naive@pit                     | zero-shot                            | median      |                        |          0.45  |    0.404 |  0.45  |      0.038 |  61.694 |       4.958 |
| drift30+ew10@pit              | zero-shot                            | median+hyst |                        |          0.461 |    0.408 |  0.452 |      0.009 |  65.968 |       4.984 |
| drift30+ew10@pit              | zero-shot                            | median      |                        |          0.501 |    0.413 |  0.46  |      0.067 |  65.007 |       5.104 |
| naive@pit                     | zero-shot                            | median+k3   |                        |          0.384 |    0.442 |  0.483 |      0.002 |  60.976 |       5.213 |
| Timestral-5M+ew10             | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.494 |    0.442 |  0.479 |      0.047 |  65.291 |       5.289 |
| naive@thr+pit                 | zero-shot                            | median+hyst |                        |          0.399 |    0.455 |  0.496 |      0.004 |  64.456 |       5.357 |
| Timestral-5M                  | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.45  |    0.453 |  0.494 |      0.035 |  64.667 |       5.391 |
| drift30+ew10@pit              | zero-shot                            | median+k3   |                        |          0.412 |    0.449 |  0.498 |      0.009 |  63.394 |       5.392 |
| naive@thr+pit                 | zero-shot                            | median      |                        |          0.417 |    0.462 |  0.503 |      0.031 |  63.023 |       5.449 |
| Timestral-5M+cov              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.446 |    0.462 |  0.502 |      0.047 |  63.406 |       5.47  |
| Timestral-5M+cov+ew10         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.486 |    0.458 |  0.498 |      0.053 |  63.612 |       5.473 |
| drift30@pit                   | zero-shot                            | median+hyst |                        |          0.446 |    0.478 |  0.517 |      0.033 |  66.719 |       5.618 |
| Timestral-5M+cov@pit          | zero-shot                            | median+hyst |                        |          0.395 |    0.487 |  0.528 |      0.027 |  61.723 |       5.673 |
| Timestral-5M@pit              | zero-shot                            | median+hyst |                        |          0.375 |    0.493 |  0.531 |      0.016 |  60.848 |       5.684 |
| naive@thr+pit                 | zero-shot                            | median+k3   |                        |          0.359 |    0.491 |  0.534 |      0.002 |  61.095 |       5.701 |
| Timestral-5M+ew10             | zero-shot                            | median+hyst |                        |          0.377 |    0.487 |  0.534 |      0.018 |  59.481 |       5.718 |
| Timestral-5M                  | zero-shot                            | median+hyst |                        |          0.361 |    0.498 |  0.537 |      0.013 |  59.833 |       5.729 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+hyst |                        |          0.373 |    0.5   |  0.541 |      0.031 |  57.753 |       5.789 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+hyst |                        |          0.373 |    0.5   |  0.541 |      0.031 |  57.753 |       5.789 |
| Timestral-5M+cov              | zero-shot                            | median+hyst |                        |          0.353 |    0.504 |  0.544 |      0.02  |  58.265 |       5.79  |
| Timestral-5M+ew10@pit         | zero-shot                            | median+hyst |                        |          0.35  |    0.496 |  0.544 |      0.013 |  57.271 |       5.791 |
| drift30@pit                   | zero-shot                            | median      |                        |          0.494 |    0.491 |  0.533 |      0.111 |  64.878 |       5.839 |
| drift30@pit                   | zero-shot                            | median+k3   |                        |          0.395 |    0.52  |  0.549 |      0.013 |  64.92  |       5.881 |
| naive@thr                     | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.308 |    0.527 |  0.559 |      0.002 |  58.628 |       5.899 |
| Timestral-5M+cov@pit          | zero-shot                            | median+k3   |                        |          0.317 |    0.533 |  0.563 |      0.004 |  57.477 |       5.943 |
| Timestral-5M@pit              | zero-shot                            | median      |                        |          0.459 |    0.507 |  0.548 |      0.177 |  57.253 |       5.956 |
| Timestral-5M+cov@pit          | zero-shot                            | median      |                        |          0.501 |    0.5   |  0.545 |      0.193 |  57.896 |       5.969 |
| Timestral-5M+cov              | zero-shot                            | median      |                        |          0.421 |    0.509 |  0.554 |      0.157 |  54.765 |       5.979 |
| Timestral-5M                  | zero-shot                            | median      |                        |          0.457 |    0.509 |  0.552 |      0.18  |  55.921 |       5.992 |
| Timestral-5M@pit              | zero-shot                            | median+k3   |                        |          0.31  |    0.536 |  0.569 |      0.007 |  56.578 |       6     |
| naive                         | zero-shot                            | median+hyst |                        |          0.299 |    0.536 |  0.573 |      0.007 |  54.422 |       6.029 |
| Timestral-5M                  | zero-shot                            | median+k3   |                        |          0.288 |    0.536 |  0.576 |      0.002 |  54.013 |       6.045 |
| Timestral-5M+ew10             | zero-shot                            | median      |                        |          0.517 |    0.493 |  0.552 |      0.228 |  55.075 |       6.056 |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median      |                        |          0.468 |    0.502 |  0.559 |      0.202 |  53.508 |       6.076 |
| Timestral-5M+cov+ew10         | zero-shot                            | median      |                        |          0.468 |    0.502 |  0.559 |      0.202 |  53.508 |       6.076 |
| Timestral-5M+ew10             | zero-shot                            | median+k3   |                        |          0.29  |    0.538 |  0.581 |      0.002 |  54.516 |       6.103 |
| Timestral-5M+cov              | zero-shot                            | median+k3   |                        |          0.282 |    0.54  |  0.582 |      0.004 |  53.032 |       6.106 |
| Timestral-5M+ew10@pit         | zero-shot                            | median      |                        |          0.461 |    0.504 |  0.563 |      0.208 |  52.721 |       6.108 |
| naive                         | zero-shot                            | median      |                        |          0.31  |    0.542 |  0.585 |      0.051 |  52.424 |       6.165 |
| Timestral-5M+cov+ew10         | zero-shot                            | median+k3   |                        |          0.284 |    0.542 |  0.589 |      0.004 |  52.09  |       6.17  |
| Timestral-5M+cov+ew10@pit     | zero-shot                            | median+k3   |                        |          0.284 |    0.542 |  0.589 |      0.004 |  52.09  |       6.17  |
| Timestral-5M+ew10@pit         | zero-shot                            | median+k3   |                        |          0.275 |    0.554 |  0.595 |      0     |  52.669 |       6.227 |
| CATT+TCT                      | supervised (10 seeds)                | median+hyst | per seed               |          0.258 |    0.555 |  0.606 |      0.001 |  50.57  |       6.32  |
| CATT+TCT                      | supervised (10 seeds)                | median      | per seed               |          0.258 |    0.556 |  0.607 |      0.002 |  50.518 |       6.332 |
| naive                         | zero-shot                            | median+k3   |                        |          0.259 |    0.569 |  0.618 |      0.002 |  50.527 |       6.442 |
| CATT+TCT                      | supervised (10 seeds)                | median+k3   | per seed               |          0.217 |    0.598 |  0.652 |      0.001 |  47.855 |       6.737 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+hyst |                        |          0.911 |    0.556 |  0.584 |      0.222 |  63.305 |       6.777 |
| LSTM                          | supervised (10 seeds)                | median+hyst | per seed               |          0.223 |    0.61  |  0.656 |      0.001 |  49.877 |       6.781 |
| LSTM                          | supervised (10 seeds)                | median      | per seed               |          0.223 |    0.61  |  0.657 |      0.003 |  49.621 |       6.792 |
| Timestral-5M@thr+pit          | zero-shot                            | median+hyst |                        |          0.849 |    0.567 |  0.594 |      0.206 |  64.49  |       6.813 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+hyst |                        |          0.67  |    0.583 |  0.615 |      0.135 |  63.161 |       6.832 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+hyst |                        |          0.678 |    0.596 |  0.635 |      0.137 |  64.381 |       7.041 |
| TCN                           | supervised (10 seeds)                | median+hyst | per seed               |          0.191 |    0.644 |  0.687 |      0     |  47.484 |       7.057 |
| TCN                           | supervised (10 seeds)                | median      | per seed               |          0.195 |    0.649 |  0.692 |      0.015 |  46.954 |       7.114 |
| Timestral-5M@thr+pit          | zero-shot                            | median+k3   |                        |          0.475 |    0.627 |  0.663 |      0.075 |  58.812 |       7.117 |
| LSTM                          | supervised (10 seeds)                | median+k3   | per seed               |          0.19  |    0.644 |  0.693 |      0     |  46.594 |       7.117 |
| Timestral-5M@thr              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.497 |    0.636 |  0.666 |      0.113 |  57.725 |       7.166 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.523 |    0.632 |  0.664 |      0.111 |  57.025 |       7.172 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median+k3   |                        |          0.499 |    0.636 |  0.672 |      0.084 |  59.231 |       7.228 |
| Timestral-5M+cov@thr          | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.568 |    0.634 |  0.667 |      0.149 |  55.748 |       7.248 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median+k3   |                        |          0.333 |    0.672 |  0.707 |      0.04  |  58.064 |       7.404 |
| TCN                           | supervised (10 seeds)                | median+k3   | per seed               |          0.157 |    0.679 |  0.725 |      0     |  43.822 |       7.408 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median+k3   |                        |          0.346 |    0.681 |  0.719 |      0.029 |  60.94  |       7.535 |
| DAST                          | supervised (10 seeds)                | median+hyst | per seed               |          0.157 |    0.695 |  0.738 |      0.001 |  45.752 |       7.536 |
| Timestral-5M+ew10@thr         | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.486 |    0.663 |  0.706 |      0.109 |  55.454 |       7.552 |
| DAST                          | supervised (10 seeds)                | median      | per seed               |          0.159 |    0.697 |  0.74  |      0.007 |  45.374 |       7.56  |
| drift30+ew10@thr+pit          | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.262 |    0.714 |  0.734 |      0.011 |  56.786 |       7.601 |
| drift30+ew10@thr+pit          | zero-shot                            | median+hyst |                        |          0.262 |    0.714 |  0.734 |      0.011 |  56.786 |       7.601 |
| drift30+ew10@thr+pit          | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.271 |    0.712 |  0.736 |      0.022 |  55.138 |       7.633 |
| Transformer                   | supervised (10 seeds)                | median+hyst | per seed               |          0.133 |    0.728 |  0.767 |      0     |  43.926 |       7.805 |
| drift30+ew10@thr+pit          | zero-shot                            | median      |                        |          0.284 |    0.734 |  0.755 |      0.042 |  54.904 |       7.833 |
| drift30+ew10@thr+pit          | zero-shot                            | median+k3   |                        |          0.215 |    0.732 |  0.763 |      0.009 |  51.543 |       7.845 |
| Transformer                   | supervised (10 seeds)                | median      | per seed               |          0.134 |    0.732 |  0.772 |      0.002 |  43.727 |       7.851 |
| DAST                          | supervised (10 seeds)                | median+k3   | per seed               |          0.131 |    0.731 |  0.774 |      0.001 |  43.435 |       7.867 |
| drift30+ew10@thr              | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.2   |    0.763 |  0.788 |      0.009 |  52.502 |       8.078 |
| Transformer                   | supervised (10 seeds)                | median+k3   | per seed               |          0.111 |    0.76  |  0.799 |      0     |  40.951 |       8.102 |
| Timestral-5M@thr              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.144 |    0.768 |  0.807 |      0.016 |  44.017 |       8.213 |
| Timestral-5M+cov+ew10@thr+pit | zero-shot                            | median      |                        |          1.047 |    0.654 |  0.711 |      0.67  |  48.205 |       8.22  |
| Timestral-5M+cov@thr          | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.144 |    0.772 |  0.812 |      0.018 |  42.716 |       8.264 |
| Timestral-5M@thr+pit          | zero-shot                            | median      |                        |          1.237 |    0.641 |  0.696 |      0.745 |  48.667 |       8.274 |
| naive@thr                     | zero-shot                            | median+hyst |                        |          0.111 |    0.779 |  0.816 |      0.007 |  38.376 |       8.274 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.149 |    0.77  |  0.814 |      0.022 |  42.342 |       8.287 |
| drift30+ew10@thr              | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.124 |    0.797 |  0.818 |      0.004 |  48.969 |       8.301 |
| HistGB                        | supervised (10 seeds)                | median+hyst | per seed               |          0.091 |    0.779 |  0.821 |      0     |  35.822 |       8.302 |
| naive@thr                     | zero-shot                            | median      |                        |          0.111 |    0.781 |  0.821 |      0.013 |  37.265 |       8.319 |
| Timestral-5M+cov@thr+pit      | zero-shot                            | median      |                        |          1.341 |    0.636 |  0.691 |      0.816 |  48.363 |       8.338 |
| Timestral-5M+ew10@thr         | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.122 |    0.801 |  0.833 |      0.016 |  44.744 |       8.45  |
| naive@thr                     | zero-shot                            | median+k3   |                        |          0.071 |    0.806 |  0.844 |      0.002 |  36.508 |       8.509 |
| Timestral-5M+ew10@thr+pit     | zero-shot                            | median      |                        |          1.1   |    0.67  |  0.734 |      0.716 |  44.861 |       8.512 |
| TSMixer                       | supervised (10 seeds)                | median+hyst | per seed               |          0.084 |    0.811 |  0.845 |      0     |  39.129 |       8.539 |
| TSMixer                       | supervised (10 seeds)                | median      | per seed               |          0.087 |    0.812 |  0.847 |      0.007 |  38.776 |       8.558 |
| Timestral-5M@thr              | zero-shot                            | median+hyst |                        |          0.098 |    0.808 |  0.847 |      0.009 |  40.005 |       8.565 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+hyst |                        |          0.093 |    0.815 |  0.85  |      0.011 |  39.749 |       8.59  |
| drift30+ew10@thr              | zero-shot                            | median+hyst |                        |          0.111 |    0.833 |  0.848 |      0.004 |  48.04  |       8.592 |
| HistGB                        | supervised (10 seeds)                | median      | per seed               |          0.109 |    0.801 |  0.849 |      0.062 |  31.062 |       8.608 |
| Ridge                         | supervised (10 seeds)                | median+hyst | per seed               |          0.084 |    0.828 |  0.855 |      0.002 |  40.073 |       8.633 |
| Timestral-5M+cov@thr          | zero-shot                            | median+hyst |                        |          0.086 |    0.819 |  0.855 |      0.007 |  40.052 |       8.633 |
| drift30@thr+pit               | zero-shot                            | median+hyst |                        |          0.22  |    0.839 |  0.849 |      0.016 |  61.458 |       8.706 |
| drift30@thr+pit               | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.22  |    0.839 |  0.849 |      0.016 |  61.458 |       8.706 |
| HistGB                        | supervised (10 seeds)                | median+k3   | per seed               |          0.058 |    0.825 |  0.865 |      0     |  32.107 |       8.709 |
| Ridge                         | supervised (10 seeds)                | median      | per seed               |          0.1   |    0.835 |  0.862 |      0.04  |  37.481 |       8.728 |
| drift30@thr+pit               | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.253 |    0.842 |  0.85  |      0.038 |  61.769 |       8.757 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median      |                        |          0.115 |    0.826 |  0.866 |      0.084 |  35.818 |       8.782 |
| TSMixer                       | supervised (10 seeds)                | median+k3   | per seed               |          0.068 |    0.84  |  0.872 |      0     |  36.56  |       8.789 |
| Timestral-5M@thr              | zero-shot                            | median      |                        |          0.135 |    0.828 |  0.865 |      0.086 |  38.023 |       8.798 |
| Timestral-5M+cov@thr          | zero-shot                            | median      |                        |          0.118 |    0.833 |  0.868 |      0.075 |  37.568 |       8.808 |
| drift30@thr+pit               | zero-shot                            | median+k3   |                        |          0.171 |    0.85  |  0.866 |      0.009 |  56.155 |       8.829 |
| drift30+ew10@thr              | zero-shot                            | median+k3   |                        |          0.086 |    0.862 |  0.875 |      0.002 |  45.923 |       8.836 |
| Timestral-5M@thr              | zero-shot                            | median+k3   |                        |          0.064 |    0.85  |  0.878 |      0.002 |  39.603 |       8.841 |
| Timestral-5M+cov+ew10@thr     | zero-shot                            | median+k3   |                        |          0.06  |    0.855 |  0.88  |      0.004 |  38.015 |       8.858 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+hyst |                        |          0.08  |    0.846 |  0.878 |      0.013 |  38.299 |       8.859 |
| drift30+ew10@thr              | zero-shot                            | median      |                        |          0.118 |    0.855 |  0.876 |      0.031 |  45.16  |       8.879 |
| Ridge                         | supervised (10 seeds)                | median+k3   | per seed               |          0.067 |    0.853 |  0.883 |      0     |  37.039 |       8.898 |
| drift30@thr+pit               | zero-shot                            | median      |                        |          0.268 |    0.855 |  0.864 |      0.073 |  58.957 |       8.919 |
| Timestral-5M+cov@thr          | zero-shot                            | median+k3   |                        |          0.062 |    0.862 |  0.889 |      0.002 |  38.69  |       8.948 |
| Timestral-5M+ew10@thr         | zero-shot                            | median      |                        |          0.095 |    0.855 |  0.892 |      0.075 |  34.009 |       9.019 |
| Timestral-5M+ew10@thr         | zero-shot                            | median+k3   |                        |          0.047 |    0.879 |  0.905 |      0.007 |  36.311 |       9.098 |
| drift30@thr                   | zero-shot                            | risk*       | {"p_on": 0.1, "k": 1}  |          0.12  |    0.884 |  0.899 |      0.004 |  58.796 |       9.111 |
| drift30@thr                   | zero-shot                            | quantile*   | {"q": 0.3, "k": 1}     |          0.08  |    0.926 |  0.939 |      0     |  59.752 |       9.473 |
| HistGB@resid                  | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.025 |    0.932 |  0.949 |      0     |  31.125 |       9.516 |
| drift30@thr                   | zero-shot                            | median+hyst |                        |          0.055 |    0.946 |  0.95  |      0     |  63.033 |       9.553 |
| drift30@thr                   | zero-shot                            | median+k3   |                        |          0.047 |    0.951 |  0.955 |      0     |  57.409 |       9.599 |
| drift30@thr                   | zero-shot                            | median      |                        |          0.067 |    0.955 |  0.959 |      0.02  |  60.71  |       9.662 |
| TSMixer@resid                 | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.013 |    0.955 |  0.968 |      0     |  32.535 |       9.689 |
| DAST@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0.007 |    0.972 |  0.98  |      0     |  27.812 |       9.805 |
| LSTM@resid                    | supervised, val-calibrated (3 seeds) | quantile*   | per seed               |          0     |    1     |  1     |      0     | nan     |      10     |

