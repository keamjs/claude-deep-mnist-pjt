# Claude Deep MNIST Project

MNIST 데이터셋으로 학습한 CNN 모델을 이용해 손글씨 숫자(0-9)를 인식하는 프로젝트입니다.
데스크톱(Tkinter) 버전과 브라우저에서 실행되는 웹(Flask) 버전 두 가지로 제공됩니다.

## 구성

```
.
├── train_model.py          # MNIST CNN 학습 스크립트 (mnist_cnn.keras 생성)
├── recognize_app.py        # 데스크톱 버전 (Tkinter GUI)
├── Run_Digit_Recognizer.bat# 데스크톱 버전 실행 (더블클릭)
├── requirements.txt        # 데스크톱 버전 의존성
└── web_version/
    ├── app.py               # 웹 버전 Flask 서버
    ├── templates/index.html # 페이지 레이아웃
    ├── static/script.js     # 캔버스 드로잉 + 예측 요청
    ├── static/style.css     # 스타일 (확률 바 차트 포함)
    ├── requirements.txt     # 웹 버전 의존성
    └── Run_Web_Version.bat  # 웹 버전 실행 (더블클릭)
```

학습된 모델 파일(`mnist_cnn.keras`)은 용량과 바이너리 특성상 이 저장소에는 포함되어
있지 않습니다. 아래 안내에 따라 직접 학습해서 생성해 주세요.

## 모델 학습

```bash
pip install -r requirements.txt
python train_model.py
```

MNIST 데이터셋(6만 장 학습 / 1만 장 테스트)으로 5 epoch 학습 후, 같은 폴더에
`mnist_cnn.keras`가 생성됩니다.

## 데스크톱 버전 실행

`mnist_cnn.keras`가 이 폴더에 있어야 합니다.

```bash
pip install -r requirements.txt
python recognize_app.py
```

또는 Windows에서 `Run_Digit_Recognizer.bat`을 더블클릭하면 콘솔 창 없이 바로 실행됩니다.

- 캔버스에 마우스로 숫자를 그린 뒤 **Predict** 버튼을 누르면 예측 결과와 확신도(%)가 표시됩니다.
- **Clear** 버튼으로 캔버스를 지울 수 있습니다.

## 웹 버전 실행

`mnist_cnn.keras`를 `web_version/model/mnist_cnn.keras` 경로에 복사해 주세요.

```bash
cd web_version
pip install -r requirements.txt
python app.py
```

브라우저에서 `http://localhost:5000` 접속. Windows에서는 `web_version/Run_Web_Version.bat`을
더블클릭하면 서버 실행부터 브라우저 열기까지 자동으로 처리됩니다.

- 캔버스에 마우스나 터치로 숫자를 그린 뒤 **Predict**를 누르면 예측 숫자, 확신도와 함께
  0-9 각 숫자에 대한 확률 막대 그래프가 표시됩니다.
- 서버는 `POST /predict`에서 캔버스 이미지를 base64 PNG로 받아 28x28로 리사이즈한 뒤
  모델에 입력합니다.

## 모델 구조

`train_model.py`에 정의된 CNN 구조:

```
Input(28, 28, 1)
→ Conv2D(32, 3x3, relu) → MaxPooling2D(2x2)
→ Conv2D(64, 3x3, relu) → MaxPooling2D(2x2)
→ Flatten → Dropout(0.5)
→ Dense(128, relu) → Dense(10, softmax)
```

- Optimizer: Adam
- Loss: sparse categorical crossentropy
- 학습: 5 epochs, batch size 128

## 기술 스택

- Python, TensorFlow / Keras
- Tkinter (데스크톱 GUI)
- Flask, HTML/CSS/JavaScript (웹 버전)
- Pillow, NumPy
