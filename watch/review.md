# ZReaL official-pair review

## 2026-12-24 22:07 JST

判定は**未確定**。公式が正確なCAを本文で公開しておらず、オンチェーン側の発行者・devを公式主体と独立確認できない。

- 公式予告: https://x.com/ZReaL_OFFICIAL/status/2136075736436109659 （投稿IDからの時刻は2026-12-24 21:25:16 JST）
- 現時点の最重要候補: ZENITH
- mint: `BWzwDNhJWbNSpAV5q2gFYbSZTHJTCMgZ1cvdVWLppump`
- 発行署名: `3KjMVCJZcsmu2851oxe8xuD8gcGLauvANYGYRj2TZ2e5zTXBTgdwbZrDAEeeg8p58KQEjKq3zsw2fat4Dk4cEV6a`
- 発行時の手数料負担者・user・指定creator: `61aZGLEfZJZYPKQhzmfze7cHd3p9F6JXWVBzqGcAR9AM`（この発行では同一）
- 画像・名称の一致度は高いが、画像は再利用可能。元ZReaLのcreator `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4`、主要保有先 `7PwmbVPrjXKnZVBLGJDnQqScDCvm4teJc9MtUNj7m1mY` との直接経路は未確認。
- ZENITH発行者は初回取得213,545,510.450703枚を5分33秒後に全数売却。公式認定を弱める補助事情だが、それ単独で偽物とは断定しない。
- 元の主要保有先から元creatorへ0.5 SOL送金（署名 `5FcS8HDRiQ3k7DPdbJTv7CaU58MhRQmVCwJUgLf31WNmjVFjSTd9wPNvYNXLevZsEvLUvBibEtJfX9NbyHyRrcga`）、直後に元creatorが作成者手数料を5.412666718 SOL回収（署名 `4FvyXwGwj77KJ66aoET8K6wdK3xYdSxDqXjTnEUGRVRJRBh9kxqMKLy5g2Lot8ch5ZzTxpDjcNPiv2HuErUEpJ96`）。ただしZENITH資金経路との接点なし。

確信度: オンチェーン事実 **高** / ZENITHが公式ペアである判断 **低〜中** / 最終確定 **不可**。

## 12月24日 22:12 JST　同名ミントの区別と14日分の補足

- 22:03:20、先のZENITHと同じ鍵 [61aZGLEf…AR9AM](https://solscan.io/account/61aZGLEfZJZYPKQhzmfze7cHd3p9F6JXWVBzqGcAR9AM) が、新たなZPULSEを作成。CAは 8JuhBKZesg7R8ESVz55ydfUVcdTfuedZt6G5SWpLpump。[署名](https://solscan.io/tx/EjwUUsVSiR96TyAN1rej5QN6yoTYy8H3QDcJWHqRPfFnVViFFqdPLRo1CzmefxUCBjGhaGnB6JhJvapjcTorvcS)。Pumpのcreator・手数料負担者・署名者が一致し、相手通貨は元のZReaL。21:24:58発行の6SvpfbnW…とは別のミント。
- 22:06:05に同じ署名者が初回取得量と同じ213,478,505.452015枚を売却。[署名](https://solscan.io/tx/4nUkX5XxcixqxUspgX9fXEmm6wFDnq52hK7sTF9ktuSeSgRNt9F9BYpeTVRkbVsxPcRPjR4hP46KzwB3zioF5YHC)。ネイティブSOL純増は8.419846501。これら2件で同じ鍵が関与した確信度は高い。ZReaL公式による発行とは確認できない。
- 主要保有先7PwmbVPr…には、12月12日 [署名](https://solscan.io/tx/3nwAkQzCjUji29iTM2ku72qxxMCtMJbbgQPWtcNCJiNhSKm3JgnjREk5ytTyjdiwfQxD28F3FA4ZLgZ1wVFnXbED) と21日 [署名](https://solscan.io/tx/5mTbrVpUXkLQAbYZzpnARv8Xzuwm16goS6tzf5TNn9AXKoEeavqLhfhdarTBriMriQZdi1LqqtcqQsV8ye5XBvH) に計465,244.124343 nSAIが着金。受領先はどちらにも署名していない。21日の取引ではZignal・旧ZPULSEの入金経路と共通する署名者2件が出現するが、共通の交換経路でも説明できる。送金サービスの利用者が同じとは判定しない。
- 12月16日に53q5wUjL…からD9yHVy87…へ出た644.442644 USDCが2秒後に同額で7uTT8Xi5…へ移った。複数の入金が混ざるためそこで個別の帰属を保留。[署名と経路](../2026-12-24/hub.csv)
- [継続監視の明細](activity.csv) のdepthは、0が元の2件、1–4は下流の観測、−1は周辺の監視先。−1は資金経路が確定したことを意味しない。周辺では旧調査のアドレスと関連トークン口座から、22時以後に検出した取引を収録。
