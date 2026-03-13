# pytorch_gpu（Python 3.7）环境配置与运行指引

## 1. 创建并激活环境
```bash
conda create -n pytorch_gpu python=3.7 -y
conda activate pytorch_gpu
```

## 2. 安装基础科学计算依赖
```bash
conda install numpy pandas scikit-learn pyyaml matplotlib seaborn tqdm -y
pip install baostock
```

## 3. 安装 PyTorch + PyG（示例）
> 请根据你的 CUDA 版本调整 `cudatoolkit`。

```bash
conda install pytorch==1.8.1 torchvision==0.9.1 torchaudio==0.8.1 cudatoolkit=11.3 -c pytorch -y
pip install torch-geometric==2.0.3 torch-scatter==2.0.8 torch-sparse==0.6.12 torch-cluster==1.5.9 torch-spline-conv==1.2.1
```

## 4. 运行环境体检
在项目根目录执行：

```bash
python env_doctor.py
```

如果全部通过，再运行：

```bash
python main.py
```
