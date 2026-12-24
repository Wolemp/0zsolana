# ZReaL 資金移動と発行記録の照合

**[継続監視と直近14日](watch/README.md)** ｜ [公式発表との照合](watch/review.md) ｜ [追加の発行候補](watch/mints.csv)

**[ZReaL相手通貨一覧・発行ウォレットと資金源](2026-12-24/pairs.md)** ｜ [CAと署名のCSV](2026-12-24/pairs.csv)

**[直近7日と22時までの追跡速報](2026-12-24/live.md)** · [発行者の検証](2026-12-24/creator.md) · [7日間の検証メモ](2026-12-24/week.md) · [送受信・署名・ミント明細](2026-12-24/live.csv)　以下は19:09時点の固定調査。

**2026年12月24日 19:09 JST 時点**　[調査データ](2026-12-24/) · [主要34件の署名](2026-12-24/evidence.csv) · [11月25日の原調査](#november)

**12月24日16:53:22、元のZReaL発行時の署名者から、11月の最大保有先へ [6.146302231 SOL](https://solscan.io/tx/57X2gt9q2oDn1SwGWuySymNghDjywx1bKVkG3ZXhgCEfiaffWdmQHFuwcSrWiTw3UgL3CN1Aqhvaq6DCj5rVHK88) が移った。** この送金で送信元のネイティブSOL残高はゼロになった。受取先からの再送金と、この2アドレスによる新しいミント初期化は調査期間に確認していない。ペアトークンのCA・発行者は未確認。

追跡対象は Solana の公開アドレス。個人の本人確認、秘密鍵の保有者、送金目的は判定していない。取引所・ルーター・同じ送金先の利用だけでは同一主体とみなせない。金額は実際の数量で、法定通貨への換算を行っていない。

## 起点を区別する

| 対象 | 根拠 | 14日間の変化 |
|---|---|---|
| [`53q5wUj…C8WM4`](https://solscan.io/account/53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4) | 1月18日04:52:44の [CreateV2 と InitializeMint2](https://solscan.io/tx/2VpbdddDiRD4CtYc2UEF26T662QWGExbNSevYPsPGhxuLKXcnTH8r6USijr2sRHwdjyhkDGjV8tdv2e63YtZma4r) で手数料を負担し、元ミントと共同署名。約39分前に [3.194 SOL 着金](https://solscan.io/tx/4b7Vv5HvWKDixA9dcFPsSr8Rx4k48f3UkuS2paSL6rZ8QEMibX4EASEWrza8ytJ1ex63bpzAommnCpCpeCFXvVE3) | SOL −2.083463529、ZReaL ±0。成功10件、当該鍵での署名7件 |
| [`7PwmbVP…7m1mY`](https://solscan.io/account/7PwmbVPrjXKnZVBLGJDnQqScDCvm4teJc9MtUNj7m1mY) | 11月の保有順位1位。元の発行取引の署名者には含まれない | SOL +6.146303231、USDT +0.0001、ZReaL ±0。参照5件、署名0件 |

元ミントは [`GnFMf6JVRhAqPbA9r8yW16xycynKNkXfbaYbusLEpump`](https://solscan.io/token/GnFMf6JVRhAqPbA9r8yW16xycynKNkXfbaYbusLEpump)。今回の照会で11月の最大保有先のZReaL残高は **253,217,834.770287**、作成時の署名者は **18,569.990345**。過去の順位は11月時点のもので、全保有者の順位は再計算していない。

## 12月24日　手数料回収から主要保有先へ

時刻は全て日本時間。SOLの増減は各取引でのアドレス残高差。手数料と口座整理による返還を含む。

| 時刻 | 記録 | 作成時署名者のSOL増減 |
|---|---|---:|
| 16:46:20 | [SweepCreatorFee / CollectCoinCreatorFee](https://solscan.io/tx/2A8VGxydRMYkKJSXyvE3ew4zsWSoZJ2dQ9cp1BkdrddFFFMp31PssxRb8WSSCYPJsNDUnxfyzv4LwUwjyQYWZd5b) | +6.114863417 |
| 16:46:21 | [ClaimCashbackV2 等](https://solscan.io/tx/8a5ag6dD6u93XfXkWABBaDeLKYXKiAzbGH4X7hBwMo8xtpPLp59ow3wbULbceUC6sqECZJFxp4qGE8fo1BE57x3) | +0.000628825 |
| 16:46:22 | [WithdrawExcessLamports 等](https://solscan.io/tx/sUitffU77pzxMoXte2aUD9u9iP7kdF9vZhb9EC2fBjhRd6m43PZDves4PLkKyaahgrwt2cApeMqHSPyS7UNNqkR) | +0.012642655 |
| 16:53:22 | [主要保有先に送金](https://solscan.io/tx/57X2gt9q2oDn1SwGWuySymNghDjywx1bKVkG3ZXhgCEfiaffWdmQHFuwcSrWiTw3UgL3CN1Aqhvaq6DCj5rVHK88)。送金額 6.146302231 と手数料 0.000005004 | −6.146307235 |

回収前の残高は0.018172337 SOL。上記の間に第三者から1 lamportの入金がある。回収額全体を単一銘柄に帰属させることはできない。

**類似アドレスに注意。** 17:00:03の [0.0001 USDT](https://solscan.io/tx/51TK43CUWqF6AigpQVpwYgjAkTfXf7dd1Jz4AV97oCG3b6GeKbsMf8dumCRDNrZrU336MVfRhLkYT24S5AZGFTzR) と17:00:10の [0.000001 SOL](https://solscan.io/tx/3bW7RTcojvRYgCk4jaDjMkZcLiMmYgPzKWKk9sMjMbKSW8SZej7zdF4TyA1dVbaMAJR34YBRmDiGg7XpS8iJg9XE) の送信者は `53q5NHfrdqLXfj7ptcmJUdQZPFatr8E2iVTG11x9PWM4`。元の `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4` とは別の鍵であり、意図は不明。省略表示で送信元を結合しない。

## 12月16日　USDCの2段階転送

1. 03:40:26に [作成者手数料の回収を含む取引](https://solscan.io/tx/2WzKz3SmpEh5zMhPW8ggKqM5LBbjMntUscZcGbZFgbAVv8YP6SdnY5fdocTb6zV6GaF8FeyY2WsV6a6PxEtRC3bq)。署名者の純増は9.545379106 SOL。
2. 03:42:05に [スワップ](https://solscan.io/tx/2aeXKfApA34hZvjqFYFbdxWRMLLhbTCowSVvqRmeuf3Dz6v7A6xpGCFGDru5uuWzcmvtJsceUa81pdzeYKns8Mbk)。同じアドレスでSOL −11.609910024、USDC +644.353803。
3. 03:42:41に [`53q5wUj…C8WM4`](https://solscan.io/account/53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4) から [`D9yHVy8…dcybB`](https://solscan.io/account/D9yHVy87QVSW6SVck1fdfNcKanbLjbMNhgWRsmddcybB) へ [644.442644 USDC](https://solscan.io/tx/RsKqP8eoDkf3ztWjr9hNSpeMmAPLBXibCLGAxrqoMGnXq2jnsYpXXfxVAVmPVo3jJHzEijwqZa34uYNz7SPKZWf)。直前の交換額より0.088841 USDC多い。
4. 03:42:43に中継先から [`7uTT8Xi…Xi8pZ`](https://solscan.io/account/7uTT8Xi5RWXzy7h9XL244GRgEycDYDhLjr3ZyNdXi8pZ) へ [同額が移動](https://solscan.io/tx/5fdqd5Kvpp3zUupBakekyx2mYsyGuTyYtoz31NdyhTruK1GvwtKJM2VbbpnxsLjwV3V6VBhFHFtnbkyyUHMS6CYd)。到着時からの[成功30件](2026-12-24/hub.csv)には16の異なるUSDC送信元がある。合流以降の個別資金の帰属は保留した。

## 周辺で確認した独立の経路

以下は旧調査の保有先とその送受信先の記録。元の発行者による売買や、新トークンの準備とは確認していない。

| 日付 | 経路と観測内容 |
|---|---|
| 12/13–24 | DxnDNZX → Fj16UaC に [5,003,466.733247 ZReaL](https://solscan.io/tx/2bUrG4GQHYR8XUKFTz95ukZzYDURKt1LVTC5wYjzdxoHW3pyBhddtxJtwr1ZjVZS1ET2QN8dsA5vBP8macKPdmwa)。Fj16UaC → FKoyLah は12/17に [400万](https://solscan.io/tx/4JH3qcWcoKknEJsujrvSJRXc8SFv4SWwLKmGqdCAiDA1J8sjtLVgy7ggkPr6DsPaL7zRVNpfdhkoqQ3rxkfkPXxz)、7分50秒後に [同額返送](https://solscan.io/tx/5YFkQ3zHzBeiVfKyhR4GT8MRgqaE7uMecGBzJCmyNqjHE6jih83mn3nWLvLJ9Ui1EByZfwRNSDbHPDah6TP5k9rV)、12/24 06:49:36に [再び400万](https://solscan.io/tx/2hyUGDn1bT8CA1rSNC2QDFwyvgQTtRfosdymescaMo1Ss8MvdFCyYbjSAoYQQNPAXKhuewSmUKtPHR3PdDXRG9QV)。この3件の純移動は400万。FKoyLahには9MNSTiWからも [100万](https://solscan.io/tx/3vndgTc76835pKqxrqgxchCaBnBqJDf8DPzq1rESz86pFoNki5Zp32UHKAv1TRxbffDXWizr9pcZcKr324xW9g4r) が入った。|
| 12/14 | D31ooGQ のZReaLが [570,844.011765](https://solscan.io/tx/5mgoTBd3t5kZmHmYhTUmqXjWSL4gu9nPjwt6oACheKqmacRz4Au49R6inZ2KMM8FFQS5tL9eYyfcUCjV87uL2n4n) と [712,532](https://solscan.io/tx/4QQ2yXd6ofsdKtW4Z2XpzQgAwRazvLCPprfAohhyZFAhZKaEcu8nDwziyxXWpbT51bp27EAVRPJTKrAUpHLe6Neu) 減少。同じ2件のネイティブSOL純増は計28.316364881。|
| 12/22 | 32tRbPR で [3,341,456.301503 ZReaL減・61.837131270 SOL増](https://solscan.io/tx/xJz19odEtp3S9iXYpY3VfPNKyyLQiY8iypcYjefQPXXa6TcxhUwQSu1DZG31GbpCNKgs9NJ9RP18rtY5UG8eZ6E)。18:49:15に4ca9rmnへ [110 SOL](https://solscan.io/tx/5wq4HFi3Pkx3fLPcCgSS5JEhhfGabBLT9nv32tpSK4ehsRdZ8hpsgj9A4VpdBsAMCZo6UAaGjC5YjEL1j6No1EzD)、18:52:56に8DfHuYFへ [109.999991 SOL](https://solscan.io/tx/5sKHw6CTZaaHYhiakDA3JiwiMJ7pXoUAZjgdFkfV17nwKUmSFop5LVcgxqgtwQCXcBBXk5dkumteBq4yuNcLGRqT)。中継分の差は0.000009 SOL。110 SOL全額を先の交換に結び付けられない。|
| 12/22–24 | GdxuJke → ChxczxS の [1,860,634 ZReaL](https://solscan.io/tx/5uvFMS54ty7a47vPkg1dgvYSYZziZ3YqsYAx1okvXJ8CqLSPK3pR6goNNZHTS5mVLru7qdQawQReZUxnKCHyXSjH) は移転。受取側には既存残高があり、12/24 17:04の [62,946.561307 ZReaL減・1.648465050 SOL増](https://solscan.io/tx/32zX3LRxfysikk1vzSA4fRDCBijiAsKaJHxiLyKHwh6Cokr3i4ywfsaWQ6tbrcdrFCn7F9bBetgdwjrYjH4n5b55) と分けた。|
| 12/24 | FHCcbEw は9件で計1,331,429.138950 ZReaL減、対応するUSDC純増は2,129.008106。途中の17:10にH1bBTTpへ [10](https://solscan.io/tx/45YkWqbDGJEtt11tEX1KASZjmtwTpnNccDQbdUZ6BF4mDq2MV8g1tf7JTyB8ruj16kGnjkVZqeti4kdMVpPQAF4C) と [1,400 USDC](https://solscan.io/tx/2nGgowuNFPSkwBewGDwKRBBhpUzqSJK1vhUa9ym8jMaFhxbiiHP5sgJyVLeMxVNkJFaZRcxWxzFPHsk4wDFZets7) を送った。|
| 12/24 | 18:19:24に3TW4n3G → HVZ3Xet へ [35.7275 SOL](https://solscan.io/tx/wQrp9eb3XshrD5tLga9ZyvCACSErDQHGxroMV4KfzNDV3aT6vFoqeAkBL24WBywYJYju8VXjTosM735y6BdTGYP)、62秒後にHVZ3Xet → F5fNKoG へ [35.746323996 SOL](https://solscan.io/tx/2GdijH4eC6LAXx2T3nVtdNJRB8Lmf9AUpgqmkWYKXZJMwDig1TWQi1sJUH7KY25yHk1Yx9XaJYeVKXe9VdvcGTMp)。後者には従前の残高分も含まれる。|

**旧ラベルの再点検**　[`4AMGF2h…avx1d`](https://solscan.io/account/4AMGF2hf5t3nEKfQSPsLvhcpS4HrQUV2opRwEmhavx1d) は [`35dszeQ…WMvji`](https://solscan.io/account/35dszeQQQzkMvjcmyrPWPnN5ZyK9ZjYkNp9kKXZWMvji) がトークン口座の所有者として記録された wrapped SOL 口座（getAccountInfo、slot 485363163）。後者はオフカーブであり、複数の交換経路に出現する。1月16日の [最初の着金](https://solscan.io/tx/3msjYdibz1sXLQNeYBukBXfziMEhFAg2MYSB8cEN9oQEJdNtiuoKYSBnmfENZuKdBAjgeMkmwVDTYVeZfgDeyAsS) もスワップを含む。これらを独立した個人の資金元・出金先と扱わない。

## ペアトークンと画像の照合

**12月24日17:00:00 JST以前** に対象を絞った。[ZReaLの予告](https://x.com/ZReaL_OFFICIAL/status/2135804607305572631) には名称の伏せ字と [電波望遠鏡の画像](https://pbs.twimg.com/media/HaPm5jmXIAAGWGv.jpg?name=orig) があり、[引用投稿](https://x.com/ShinjukuSokai/status/2135805452755882203) は年末リリースに言及。いずれも新しいCAの確定根拠にはならない。

赤いZと波形の参照画像、および公式予告の画像のどちらにも、下記標本で一致するアイコンは確認できなかった。**発行されていないとは断定できない。** 検索時点のメタデータを使用しており、過去の画像差し替え、別のローンチ手段、検索に出ない銘柄や時間帯は網羅していない。

| 対象 | ミント数 | 画像照合済みのミント数 |
|---|---:|---:|
| Pumpの発行権限を参照、03:27:54–03:42:54 | 730 | 724 |
| 同じく16:45:00–17:00:00 | 605 | 600 |
| Jupiter・DEX Screenerによる名称検索で時刻が範囲内 | 211 | 203 |

照合できたのは延べ1,527件。画像の重複あり。名称検索ではZ李、ZReaL、Signal、Zignal、Pulse等を調べた。時刻不明29件と時刻超過2件は別集計。[名称が似た12件](2026-12-24/names.csv) は初期化署名と時刻も個別に確認。「Z李REAL 2NDARY COIN」は9月16日、「The First Signal」は12月20日の作成で、いずれも画像が異なる。名称・絵柄のみで公式認定は行わない。

## データの読み方

- 期間は2026年12月10日19:09:00から24日19:09:00まで。11月の174件とzinsiderの中核10件・上位30件を重複除去した202件に、今回の経路で見つけた6件を追加。成功した取引だけを使用。集計はSolana mainnetの公開RPC記録に基づく。
- [対象と集計](2026-12-24/coverage.csv) の ATA14 は中核と追加経路等の31件。[Helius getTransactionsForAddress](https://www.helius.dev/docs/rpc/gettransactionsforaddress) に tokenAccounts=balanceChanged を指定し期間中をページング。direct20 の177件は最新200署名内の期間中の成功最大20件を調べた標本。0件は活動なしを保証しない。
- [アドレス別残高差](2026-12-24/balances.csv) は1,990取引、74アドレスで参照あり。署名なしの参照も含む。up/down は取引ごとの純増・純減の絶対値の合計。[送金命令](2026-12-24/transfers.csv) は追跡先を含むSOL・wSOL・USDC・USDT・ZReaLの解析可能な命令。内部命令、スワップ、口座所有者への変換があるため、行の単純合算は不可。手数料や口座閉鎖を含む純増減は残高差を優先。
- [ZReaL専用口座](2026-12-24/zreal_ata.csv) はToken-2022の標準関連トークン口座を別途照会。35dszeQの経路口座を除く207件中32件で数量変化。[専用口座の詳細](2026-12-24/zreal_events.csv) は155取引。非標準口座は対象外。前項と重複除去すると計2,032取引。これらの標本内に解析されたミント初期化は0件。
- [画像記録](2026-12-24/icons.csv) は取得した画像のSHA-256、64×64 RGBの平均絶対差、グレースケールDCT低周波8×8を中央値で二値化したハミング距離。候補条件は距離10以下または平均絶対差12以下。ref は赤いZ、teaser は予告画像。空白は未取得。画像本体は収録していない。
- [検算スクリプト](2026-12-24/verify.py) は Python 3 で `python 2026-12-24/verify.py`。さらに `--rpc` で主要34件の署名・slot・手数料と収録した残高差を再照会。環境変数 HELIUS_API_KEY が未設定の場合は公開RPCを使用する。RPC側の履歴保持とレート制限に依存する。

---

<a id="november"></a>

## 2026年11月25日版　0zsolana — $ZReaL 上位 100 保有者の資金の流れとつながり

- トークン (Solana): `GnFMf6JVRhAqPbA9r8yW16xycynKNkXfbaYbusLEpump` ($ZReaL)
- 取得日時: **2026-11-25T08:27:12Z** (slot 473679111)。保有者 5,515・供給 660,068,804
- 結果: **65 クラスタ・174 ウォレット** (うち上位 100 の保有者 82・上位 100 の保有者を 2 つ以上含むクラスタ 10)。載せたウォレットの保有合計は供給の 73.3396%
- 直近 14 日に資金の動きがあったウォレット: **52** (`active_14d.csv`)

オンチェーンの公開データだけで作っています。つながりは下の基準による機械的な判定で、同じ持ち主であることの証明ではありません。根拠は各行のトランザクション署名で確かめられます。投資助言ではありません (NFA / DYOR)。

## 直近 14 日に動きがあったウォレット (`active_14d.csv`)

取得日時から 14 日以内に SOL かトークンの入出金があったもの。並びはクラスタ順・保有量順。

| wallet | cluster | top100 rank | $ZReaL (% supply) | SOL | moves_14d | last_move_time (UTC) |
|---|---|---|---|---|---|---|
| `Eapx3wNr2FmHida6i1AbzMZhGNxkabQzkdMmB9dmynKw` | 1 | 42 | 2,000,248 (0.3030) | 9.181 | 1 | 2026-11-25T06:36:54Z |
| `Di6gFFd5DnrMMR2ibTPnK9z4ExQ6FtETNkzAwjERw8yH` | 1 | 79 | 1,029,568 (0.1560) | 0.020 | 4 | 2026-11-22T03:49:52Z |
| `7PwmbVPrjXKnZVBLGJDnQqScDCvm4teJc9MtUNj7m1mY` | 2 | 1 | 253,217,835 (38.3623) | 0.020 | 9 | 2026-11-23T19:26:55Z |
| `5VpKSovqMhcPVfvTcACFwkgVZ2m5euS7K9RYb97LxKmo` | 2 | 26 | 3,022,819 (0.4580) | 2.902 | 3 | 2026-11-18T01:33:42Z |
| `53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4` | 2 | - | 18,570 (0.0028) | 0.232 | 25 | 2026-11-23T19:14:51Z |
| `HVZ3XetiufiWRyXiiZbxFjwAas3nLppDPAdoE742NfpL` | 3 | 7 | 6,588,413 (0.9981) | 0.000 | 5 | 2026-11-23T12:13:04Z |
| `EsUBSQNk6qwasKzFenndNfgYcSNGe2hS8JeDmPjGpUov` | 3 | 43 | 1,887,563 (0.2860) | 0.019 | 1 | 2026-11-23T13:24:27Z |
| `6oCaxsvzR5Tq4XgoBJqJjHrhz5QvQFnqAipjxkXbR6Uk` | 3 | 44 | 1,844,049 (0.2794) | 0.004 | 3 | 2026-11-23T13:55:21Z |
| `HmfqGB2CstSsFwPVnfWzHBSmgmwQ9BM5W8tQEwSzvQSC` | 3 | 56 | 1,467,887 (0.2224) | 0.019 | 3 | 2026-11-12T14:06:27Z |
| `61c7hzgaBGkuof8kw3ADSqFF58eRah4havT9ptypEmLx` | 3 | - | 673,500 (0.1020) | 0.019 | 3 | 2026-11-18T13:34:11Z |
| `F5fNKoGcTxXaUVknkLD825Yj8B7BnMZiF1KkUCn1Zk3W` | 3 | - | 0 (0.0000) | 0.015 | 54 | 2026-11-24T15:26:09Z |
| `FTpknKPS68JcvCJW9ysoV9XwESP8xgQTSJ42aFddBqjp` | 3 | - | 0 (0.0000) | 0.005 | 2 | 2026-11-23T13:24:27Z |
| `GH7GL7Bep6owThPaVgcEXMGb7MLUE2tgFwok8Tiy1aLW` | 4 | - | 0 (0.0000) | 0.024 | 1 | 2026-11-12T06:18:10Z |
| `Eq2dhsjoUAex63idA8oZ8G5Zs8DXLNpKuV6XaYX2wwK1` | 4 | - | 0 (0.0000) | 2.814 | 17+ | 2026-11-25T08:21:05Z |
| `8bWKkywwWvxv9nqiHPLey5x7bccnsJpE6jaLUWeZhrSZ` | 5 | 17 | 5,000,080 (0.7575) | 0.000 | 2 | 2026-11-23T10:06:32Z |
| `Ep1gqk8EDdErP6jeH3UJ8xdJHdPf3M9QaN3wjfYH6EWL` | 5 | 31 | 2,700,976 (0.4092) | 0.000 | 9 | 2026-11-23T10:02:53Z |
| `DCBVkWoQyFj8hXPXYWzLicZyeJkNuyuqfzAnffE174a` | 5 | - | 0 (0.0000) | 0.020 | 8 | 2026-11-23T10:07:08Z |
| `88MXozNJvEc56X9w5i3vjnrMWoCGsZmyXEHzfQQTNzUu` | 7 | 49 | 1,745,656 (0.2645) | 0.112 | 8 | 2026-11-22T16:09:21Z |
| `GdxuJke2XxtjZgPZ7QSK6TjmFdRNhJKBC98WzVWGcJzT` | 8 | 22 | 3,995,714 (0.6053) | 1.501 | 20+ | 2026-11-25T07:41:13Z |
| `CHqEpWMJo6TgH8qsf8kQRpmZutE8C2bFM4utpqBT3Fzd` | 8 | 87 | 1,000,992 (0.1516) | 0.125 | 1 | 2026-11-23T12:15:36Z |
| `5cMC89LnB3Apogsdag4HtD7GyT55bJkGtXZNF1yhSiwo` | 10 | 54 | 1,578,447 (0.2391) | 0.049 | 1 | 2026-11-19T00:31:21Z |
| `RH7WwdZ5oBRRLpoE2x8upx5GVR7pw4gpDGUvU9yYRWu` | 11 | 2 | 22,013,706 (3.3351) | 0.019 | 2 | 2026-11-17T16:29:49Z |
| `S5Q3V6GQ1gz1qrxRJPaBkcjWEAfCU87r6ouK1k1Lzmw` | 12 | 5 | 9,501,524 (1.4395) | 0.176 | 9 | 2026-11-22T15:02:26Z |
| `F9YEwzCY4siv7o6jDD36VypAhCDd2jFhZkrYM5nVCnhg` | 14 | - | 467,428 (0.0708) | 0.125 | 1 | 2026-11-21T05:30:49Z |
| `8psNvWTrdNTiVRNzAgsou9kETXNJm2SXZyaKuJraVRtf` | 17 | - | 0 (0.0000) | 2.582 | 5+ | 2026-11-25T08:27:42Z |
| `32tRbPR36Hmts7eEsuQLDKRBai9ymTz45EWhncvXYrSb` | 18 | 15 | 5,023,696 (0.7611) | 1.315 | 29+ | 2026-11-21T18:01:14Z |
| `7RmkMNQerKaVioRnmqZsHM5Gm8F3gngQG8umLNoK97q4` | 20 | - | 0 (0.0000) | 1606.195 | 40+ | 2026-11-25T08:09:26Z |
| `D31ooGQ4snUfpvULo23w8ywDDQnSQuCWpJpcj5T3hNZg` | 21 | 27 | 3,000,001 (0.4545) | 0.379 | 40 | 2026-11-25T07:41:41Z |
| `F7h6fDa6DunLWMVvztXZe1BLCnV9xLShFSugjxGTRbQJ` | 21 | - | 0 (0.0000) | 0.103 | 26 | 2026-11-19T11:32:18Z |
| `4PLFdk7JXLFUxuFkJjms4PbVtUTgVhc1FaYwk1pHzu6d` | 24 | 32 | 2,517,788 (0.3814) | 24.249 | 1 | 2026-11-24T01:49:46Z |
| `8CdKtRtqXeXPkhRGNz3PdkAMVi4oqyuoVaKUPnYpkK8Z` | 27 | 35 | 2,282,093 (0.3457) | 0.017 | 3 | 2026-11-21T15:48:41Z |
| `A89QcmUbmxPtbrVhQZ85NHqE7zNbReWCCQBBo2dWBuYX` | 30 | 40 | 2,016,494 (0.3055) | 0.036 | 19 | 2026-11-18T15:35:04Z |
| `8oWxM743EXYQZveSqkWwMDw5wSyriVZWWfTC4dZfBTgt` | 34 | 47 | 1,759,570 (0.2666) | 12.043 | 23 | 2026-11-24T22:13:37Z |
| `J2nN6a4q7DdYR97ePRgHAecijuuGmEVJysjivaVba16G` | 35 | - | 0 (0.0000) | 4.098 | 18+ | 2026-11-25T08:33:44Z |
| `7LUZXPEDnaoL4TCKxobDXerhkjXd1D8Urmdv1LjfTH2s` | 36 | 50 | 1,722,602 (0.2610) | 0.000 | 2 | 2026-11-15T15:28:24Z |
| `GLwZfMhdf9w4aoQV9b6VB4YXBpREjMU7272ygsQ9seGp` | 36 | - | 0 (0.0000) | 0.020 | 2 | 2026-11-15T15:29:55Z |
| `E9YYhHSyKo1Wid5whGhJ8QNe7VKWXDYLgMwetYbyT5bh` | 38 | 51 | 1,682,809 (0.2549) | 0.026 | 4 | 2026-11-15T14:57:37Z |
| `3Nte2XnvpZjm9GKuNkUQEqip7ZnJSDxLiex19DMxaam8` | 38 | - | 0 (0.0000) | 0.005 | 4 | 2026-11-15T14:57:17Z |
| `3eeJ1AD9yVKhTcK5T6tsKQfKc1ZuzCpDXwJrprGoeptd` | 40 | - | 607,845 (0.0921) | 0.137 | 1 | 2026-11-21T10:10:22Z |
| `97ccs6D13CB2fc9iToHms6U9AqurBGfdd6qPnQwYztHm` | 47 | 80 | 1,024,888 (0.1553) | 1.595 | 2 | 2026-11-24T02:23:52Z |
| `DQs83gpmjqdwWnAPpMjQJ5KP93KZiSbw9EF89h6ugXTg` | 47 | - | 54,193 (0.0082) | 0.727 | 9 | 2026-11-20T17:09:55Z |
| `5c9EM9y2mrr9oJcSAB6WF391CYVAzh8bAYBuPNj2ghDV` | 47 | - | 0 (0.0000) | 66.656 | 58+ | 2026-11-25T08:26:45Z |
| `7htcSFMy1RoREfFHqmrYw9pyQsE6c5x497Fo6d5saY7z` | 51 | - | 12,121 (0.0018) | 0.152 | 1 | 2026-11-20T17:26:04Z |
| `FY5hys2oTKTK43tobKL4EV3UDrUKrLC1kdcLeaZdumTx` | 53 | - | 0 (0.0000) | 0.616 | 11+ | 2026-11-25T04:00:00Z |
| `4gr2RNsn5gQao8EUnxP164j4rubXRDgLrZhr9BUx2Jj2` | 56 | 83 | 1,018,685 (0.1543) | 0.396 | 1 | 2026-11-23T11:36:22Z |
| `AaW7PnZUZ7E2cKBtjzixtfTqeZGizFj4FwyBqYw47bxi` | 56 | - | 0 (0.0000) | 9.915 | 7 | 2026-11-24T18:00:22Z |
| `4tKGXqbJapRXiw62WFfsECkqkCfYYsX9HqSNRhHJyF9E` | 60 | 92 | 1,000,269 (0.1515) | 5.001 | 29 | 2026-11-25T07:18:24Z |
| `B5vuBcV3xkqvsNuy78QuYdFPUoXZPiFDmPa8cwGA1BAX` | 63 | 97 | 962,970 (0.1459) | 0.000 | 1 | 2026-11-17T22:32:48Z |
| `4b9xEVGoryFEvnkXVMKi6fZTXEin95CSgCo7ZVFkc2Qi` | 63 | - | 0 (0.0000) | 0.247 | 3 | 2026-11-17T22:32:48Z |
| `7G9NBZjNP6TDFyXC5h2EM141nSJh9vN5bs5fHEc5dCrv` | 64 | 98 | 939,915 (0.1424) | 0.019 | 1 | 2026-11-13T06:24:40Z |
| `DYuJos5pb3CSDnx1YEAvw7kZzxTQhjecuZAMkgaYCtLL` | 64 | - | 0 (0.0000) | 1122.617 | 12+ | 2026-11-24T23:16:35Z |
| `3Jh5whYz4sP1Aun6W7fPg6E73b9Ea3nUsBozD6PVK6uy` | 65 | 100 | 890,791 (0.1350) | 0.019 | 4 | 2026-11-15T12:12:03Z |

## クラスタの一覧

| cluster | 載せたウォレット | うち上位 100 | 保有合計 (% supply) | 14 日に動きあり |
|---|---|---|---|---|
| 1 | 11 | 5 | 1.4351 | 2 |
| 2 | 9 | 4 | 42.5652 | 3 |
| 3 | 15 | 4 | 1.8879 | 7 |
| 4 | 4 | 2 | 1.2008 | 2 |
| 5 | 5 | 2 | 1.1667 | 3 |
| 6 | 4 | 2 | 0.9858 | 0 |
| 7 | 5 | 2 | 0.9685 | 1 |
| 8 | 4 | 2 | 0.7569 | 2 |
| 9 | 2 | 2 | 0.6183 | 0 |
| 10 | 3 | 2 | 0.3982 | 1 |
| 11 | 2 | 1 | 3.3351 | 1 |
| 12 | 3 | 1 | 1.4395 | 1 |
| 13 | 1 | 1 | 1.0073 | 0 |
| 14 | 2 | 1 | 0.8283 | 1 |
| 15 | 3 | 1 | 0.7752 | 0 |
| 16 | 3 | 1 | 0.7745 | 0 |
| 17 | 2 | 1 | 0.7692 | 1 |
| 18 | 1 | 1 | 0.7611 | 1 |
| 19 | 3 | 1 | 0.7143 | 0 |
| 20 | 3 | 1 | 0.5719 | 1 |
| 21 | 3 | 1 | 0.4545 | 2 |
| 22 | 1 | 1 | 0.453 | 0 |
| 23 | 2 | 1 | 0.4264 | 0 |
| 24 | 1 | 1 | 0.3814 | 1 |
| 25 | 2 | 1 | 0.3498 | 0 |
| 26 | 2 | 1 | 0.3489 | 0 |
| 27 | 1 | 1 | 0.3457 | 1 |
| 28 | 2 | 1 | 0.3393 | 0 |
| 29 | 3 | 1 | 0.3386 | 0 |
| 30 | 1 | 1 | 0.3055 | 1 |
| 31 | 2 | 1 | 0.3047 | 0 |
| 32 | 2 | 1 | 0.2748 | 0 |
| 33 | 1 | 1 | 0.2745 | 0 |
| 34 | 2 | 1 | 0.2666 | 1 |
| 35 | 2 | 1 | 0.2656 | 1 |
| 36 | 2 | 1 | 0.261 | 2 |
| 37 | 2 | 1 | 0.2569 | 0 |
| 38 | 2 | 1 | 0.2549 | 2 |
| 39 | 2 | 1 | 0.2499 | 0 |
| 40 | 2 | 1 | 0.2448 | 1 |
| 41 | 2 | 1 | 0.207 | 0 |
| 42 | 1 | 1 | 0.1768 | 0 |
| 43 | 2 | 1 | 0.1731 | 0 |
| 44 | 1 | 1 | 0.1699 | 0 |
| 45 | 3 | 1 | 0.1695 | 0 |
| 46 | 2 | 1 | 0.1652 | 0 |
| 47 | 4 | 1 | 0.1635 | 3 |
| 48 | 3 | 1 | 0.1616 | 0 |
| 49 | 2 | 1 | 0.1608 | 0 |
| 50 | 6 | 1 | 0.16 | 0 |
| 51 | 2 | 1 | 0.16 | 1 |
| 52 | 2 | 1 | 0.1595 | 0 |
| 53 | 2 | 1 | 0.157 | 1 |
| 54 | 2 | 1 | 0.1568 | 0 |
| 55 | 2 | 1 | 0.1552 | 0 |
| 56 | 2 | 1 | 0.1543 | 2 |
| 57 | 2 | 1 | 0.1518 | 0 |
| 58 | 1 | 1 | 0.1516 | 0 |
| 59 | 2 | 1 | 0.1516 | 0 |
| 60 | 1 | 1 | 0.1515 | 1 |
| 61 | 2 | 1 | 0.1515 | 0 |
| 62 | 1 | 1 | 0.1515 | 0 |
| 63 | 2 | 1 | 0.1459 | 2 |
| 64 | 2 | 1 | 0.1424 | 2 |
| 65 | 1 | 1 | 0.135 | 1 |

上位 100 の保有者が 1 つだけのクラスタは、その保有者と、直接の送受金でつながる相手 (資金元・送金先) の組です。

## ファイル

| file | 中身 |
|---|---|
| `linked_wallets.csv` | つながりがあり・残高があり・CEX でないウォレットの全部。`active_14d=true` が上 |
| `active_14d.csv` | 上のうち直近 14 日に動きがあった行だけ |
| `top100_holders.csv` | 上位 100 の保有者の全部 (クラスタに入らなかったものも)・最初の資金元 |
| `excluded_accounts.csv` | 外したもの: プール・プログラムの口座、既知の CEX、取引所と同じ動きの口座 (判定に使った数つき) |
| `summary.json` | 件数のまとめ |
| `pipeline.py` | 取得と判定のスクリプト (RPC の接続先は含まない) |

列: `wallet, cluster_id, cluster_wallets, cluster_top100_holders, top100_rank, role, link_reason, link_evidence_tx, sol_balance, token_balance, token_pct_supply, first_funder, first_funder_label, first_funding_tx, is_cex, active_14d, last_move_time, moves_14d`

## 取り方

1. **保有者**: DAS `getTokenAccounts` でこの mint のトークン口座を全部取り、持ち主ごとに合算。
2. **上位 100**: 多い順に、(a) プログラムの口座・プログラム派生アドレス (ed25519 の曲線上にない = 鍵を持たない。プール・bonding curve・vault) と (b) 既知の CEX のホットウォレットを外して 100 件。外したものは `excluded_accounts.csv`。
3. **履歴**: 各ウォレットの署名の一覧 (最大 15,000 件) と、$ZReaL のトークン口座の署名の一覧を取り、ウォレットの最古 25 件・最新 100 件・トークン口座の全件 (300 件を超える時は最古 200 + 最新 100) を `getTransaction` (jsonParsed) で読む。読んだトランザクションは 21,814 件。
4. **相手の分類**: 送受金の相手を、既知の CEX・プログラム・取引所と同じ動きの口座・ふつうのウォレットに分ける (下)。
5. **残高と直近の動き**: `getMultipleAccounts` の SOL 残高と 1 の保有量。直近 14 日は、ウォレットとトークン口座の署名 (新しい順に最大 60 件) を読み、SOL が 0.0001 以上動いた・$ZReaL が動いた・自分の署名でほかのトークンが動いた、のどれかを 1 件と数える (`moves_14d`。60 件を超える時は `N+`)。

## つながりの判定基準 (`link_reason`)

| reason | 基準 |
|---|---|
| `funded_by` / `first_funder_of` | そのウォレットの履歴でいちばん古い SOL の入金 (0.001 SOL 以上) の送り主。履歴が 15,000 件を超えるものは判定しない |
| `sol_transfer` | 0.01 SOL 以上の、送金だけのトランザクション (System・Token・ATA・ComputeBudget・Memo 以外のプログラムを呼ばない) での直接の送受金 |
| `token_transfer` | 同じく送金だけのトランザクションでの $ZReaL の直接の受け渡し (スワップは含まない) |
| `same_slot_buy(xN)` | 上位 100 のウォレットどうしが同じ slot (同一ブロック) で買った回数 |
| `adjacent_slot_buy(xN)` | 2 slot 以内の近接ブロックでの買いが 2 回以上 |

- 上の線を全部つないだ連結成分を 1 クラスタにしています。共通の資金元は、資金元のウォレットを節にして表れます。
- **線に使わないもの**: 既知の CEX、プログラムの口座、取引所と同じ動きの口座 = 直近 1,000 署名から 80 件を等間隔で読み、「送金だけのトランザクションが 3 割以上で、宛先が 20 以上かつほぼ毎回ちがう」「入金が 3 割以上で送り主が 20 以上」「送受金が 6 割以上で相手が合わせて 40 以上」のどれか。24 時間に 1,000 件以上を自分の署名で出す中継口も使いません。こうした口座からの入金は「同じ取引所から出金した」ことしか示さないためです。
- **載せる条件**: クラスタに入っている・SOL 0.001 以上か $ZReaL を持っている・上の除外に当たらない。

## 限界

- 取引所と同じ動きかどうかはふるまいでの判定で、ラベルの付いていない取引所・サービスを取りこぼす、または個人の配布用ウォレットを外すことがあります (`excluded_accounts.csv` に判定に使った数を載せています)。
- 履歴の長いウォレットは読む件数に上限があり、古い送受金を拾えていないことがあります。プログラム経由の一括送金は `token_transfer` に数えていません。
- 同じ slot での買いは偶然でも起こります (1 回だけのものは弱い根拠)。
- 資金元が同じ・送金があった、は関係の手がかりで、持ち主が同じことまでは示しません。

## English summary

Fund-flow clustering of the top 100 holders of `GnFMf6JVRhAqPbA9r8yW16xycynKNkXfbaYbusLEpump` taken at 2026-11-25T08:27:12Z. 65 clusters / 174 wallets that are linked, hold a balance and are not exchange wallets; 52 of them moved funds in the last 14 days (`active_14d.csv`). Links: first funder, direct SOL / token transfers in plain transfer transactions, same-slot or adjacent-slot buys. Pools, program-derived addresses, known exchange hot wallets and wallets that behave like exchange withdrawal wallets are excluded and never used as links. Public on-chain data only; links are heuristics, not proof of common ownership. Not financial advice.
