"""跨境电商单品利润计算器。"""

import argparse
import math
from numbers import Real
from typing import Any, Dict


def _validate_number(name: str, value: float, *, positive: bool = False) -> None:
    """校验输入是有限的实数，并满足相应的取值范围。"""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} 必须是数字")
    if not math.isfinite(value):
        raise ValueError(f"{name} 必须是有限数字")
    if positive and value <= 0:
        raise ValueError(f"{name} 必须大于 0")
    if not positive and value < 0:
        raise ValueError(f"{name} 不能为负数")


def calculate_profit(
    price: float,
    cost: float,
    shipping: float,
    platform_fee_rate: float,
    ad_cost_rate: float,
    return_loss_rate: float,
) -> Dict[str, Any]:
    """计算净利润、利润率和成本明细。

    比例参数使用 0 到 1 之间的小数，例如 15% 应传入 0.15。
    利润率也以小数返回，例如 23% 返回 0.23。
    """
    _validate_number("售价", price, positive=True)
    _validate_number("采购成本", cost)
    _validate_number("物流成本", shipping)

    rates = {
        "平台佣金比例": platform_fee_rate,
        "广告成本比例": ad_cost_rate,
        "退货损失比例": return_loss_rate,
    }
    for name, rate in rates.items():
        _validate_number(name, rate)
        if rate > 1:
            raise ValueError(f"{name} 必须在 0 到 1 之间")

    breakdown = {
        "cost": float(cost),
        "shipping": float(shipping),
        "platform_fee": float(price * platform_fee_rate),
        "ad_cost": float(price * ad_cost_rate),
        "return_loss": float(price * return_loss_rate),
    }
    total_cost = sum(breakdown.values())
    net_profit = float(price - total_cost)

    return {
        "price": float(price),
        "total_cost": total_cost,
        "net_profit": net_profit,
        "profit_margin": net_profit / price,
        "breakdown": breakdown,
    }


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="计算跨境电商单品利润")
    parser.add_argument("--price", type=float, default=100, help="售价（默认：100）")
    parser.add_argument("--cost", type=float, default=35, help="采购成本（默认：35）")
    parser.add_argument("--shipping", type=float, default=12, help="物流成本（默认：12）")
    parser.add_argument(
        "--platform-fee", type=float, default=0.15, help="平台佣金比例（默认：0.15）"
    )
    parser.add_argument("--ad-cost", type=float, default=0.10, help="广告成本比例（默认：0.10）")
    parser.add_argument(
        "--return-loss", type=float, default=0.05, help="退货损失比例（默认：0.05）"
    )
    return parser


def main() -> None:
    """读取命令行参数并展示计算结果；无参数时使用设计文档示例。"""
    args = _build_parser().parse_args()
    try:
        result = calculate_profit(
            args.price,
            args.cost,
            args.shipping,
            args.platform_fee,
            args.ad_cost,
            args.return_loss,
        )
    except (TypeError, ValueError) as exc:
        raise SystemExit(f"输入错误：{exc}") from exc

    breakdown = result["breakdown"]
    print(f"售价：{result['price']:.2f} 元")
    print(f"采购成本：{breakdown['cost']:.2f} 元")
    print(f"物流成本：{breakdown['shipping']:.2f} 元")
    print(f"平台佣金：{breakdown['platform_fee']:.2f} 元")
    print(f"广告成本：{breakdown['ad_cost']:.2f} 元")
    print(f"退货损失：{breakdown['return_loss']:.2f} 元")
    print(f"总成本：{result['total_cost']:.2f} 元")
    print(f"净利润：{result['net_profit']:.2f} 元")
    print(f"利润率：{result['profit_margin']:.2%}")


if __name__ == "__main__":
    main()
