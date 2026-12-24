# 直近7日間の検証メモ

12月17日19:50から12月24日19:50まで（2026年・日本時間）。[最新の集計と監視状況](live.md) / [取引明細](live.csv) / [前回調査](../README.md)

## 優先した2アドレス

この2件はトークン口座の残高変化を含めて期間を指定し、成功取引を再照会した。新規ミントの初期化は確認できなかった。

|アドレス|ネイティブSOL純増減|ZReaL純増減|根拠|
|---|---:|---:|---|
|[53q5wUj…](https://solscan.io/account/53q5wUjLGFBvBd4EzNSQdR5q3MuMaCaob2RWgoyC8WM4)|−0.018172337|0|12/24 16:46の[作成者手数料回収](https://solscan.io/tx/2A8VGxydRMYkKJSXyvE3ew4zsWSoZJ2dQ9cp1BkdrddFFFMp31PssxRb8WSSCYPJsNDUnxfyzv4LwUwjyQYWZd5b)等の後、16:53に[6.146302231 SOLを送金](https://solscan.io/tx/57X2gt9q2oDn1SwGWuySymNghDjywx1bKVkG3ZXhgCEfiaffWdmQHFuwcSrWiTw3UgL3CN1Aqhvaq6DCj5rVHK88)。送金後のネイティブSOL残高は0|
|[7PwmbVP…](https://solscan.io/account/7PwmbVPrjXKnZVBLGJDnQqScDCvm4teJc9MtUNj7m1mY)|+6.146303231|+239.06643|上記に加え0.000001 SOLと0.0001 USDTの着金。19:28:36に[15宛先への分配](https://solscan.io/tx/5vefVteRQTRUKCnZPwHKNbLmztsouJCS5BuRShWZEXzGDGcvpL6Q6E1JxYJYdEmtXUsuXZTjVicTJToC6BUMc1Zw)から受領。受取先の署名なし|

12/16のUSDC転送はこの期間の外。17時直後の少額送金者は元発行者と異なる。19:28の受領を買い注文や開発への関与と解釈する根拠はない。

## 周辺経路の追加確認

- **12/18–22　SOLが合流した経路**　B2tXnks → GdxuJke に [2.162251690 SOL](https://solscan.io/tx/5t2c93QtVdEy8fSuhJ62T3HWLFwxwBjuh8dqhGEZvpD5kwAhhopMb1BZadGrCLZPwo3qipwhnQ9BwBZB5TmTg4q7)。12/22 17:21に GdxuJke → 36msGVz へ [1.191813974 SOL](https://solscan.io/tx/5FTufEoWWdFvymHkfJn72FhVD6VqyG3p7aAmbbih1X5XJnEY6m37XS2TdP6Cx5gXxpvgoyuxNgiL14AjoKeengRe)、同日23:56には 36msGVz → B2tXnks へ [1.192145615 SOL](https://solscan.io/tx/43dhAC4bVPFMgTVzDbEioQ3KG7MqPZtpeSSd8mU5EMbkoFJXnHjRyUukETtAsxFRkPrxt3KCbrQVax4Q7uEo6uTJ)。最後の取引には両方の鍵が署名している。中継先には別残高があり、元の資金がそのまま循環したとは断定できない。
- **12/22　110 SOLの経路**　32tRbPR → 4ca9rmn に [110 SOL](https://solscan.io/tx/5wq4HFi3Pkx3fLPcCgSS5JEhhfGabBLT9nv32tpSK4ehsRdZ8hpsgj9A4VpdBsAMCZo6UAaGjC5YjEL1j6No1EzD)、その221秒後に 4ca9rmn → 8DfHuYF に [109.999991 SOL](https://solscan.io/tx/5sKHw6CTZaaHYhiakDA3JiwiMJ7pXoUAZjgdFkfV17nwKUmSFop5LVcgxqgtwQCXcBBXk5dkumteBq4yuNcLGRqT)。多数の入金が集まるため追跡を区切った。
- **12/24　400万ZReaLの移動**　06:49に Fj16UaC → FKoyLah へ [400万枚](https://solscan.io/tx/2hyUGDn1bT8CA1rSNC2QDFwyvgQTtRfosdymescaMo1Ss8MvdFCyYbjSAoYQQNPAXKhuewSmUKtPHR3PdDXRG9QV)。12/17の往復はこの7日間の開始直前にあたり、今回の期間集計に含めていない。
- **12/24　既存トークンの取得**　18:19に 3TW4n3G → HVZ3Xet へ [35.7275 SOL](https://solscan.io/tx/wQrp9eb3XshrD5tLga9ZyvCACSErDQHGxroMV4KfzNDV3aT6vFoqeAkBL24WBywYJYju8VXjTosM735y6BdTGYP)。62秒後に F5fNKoG へ [35.746323996 SOL](https://solscan.io/tx/2GdijH4eC6LAXx2T3nVtdNJRB8Lmf9AUpgqmkWYKXZJMwDig1TWQi1sJUH7KY25yHk1Yx9XaJYeVKXe9VdvcGTMp)。F5fNKoG は19:49:19に [約2 SOLで263,824.408332 nSAIを取得](https://solscan.io/tx/5fSgTzw722KX3pN8fB7uYiLXKdb7KzxSqBQcVYWwrXZinmMnFtiQAnaHARrjH2K256V736DM94kRx4zhm6SWLPw5)。ミントは既存の [7k35PS…](https://solscan.io/token/7k35PSHkzijfRN6FyCFJFCYpi2nNisnQFFCgtTj8hjXY) で、新規発行の証拠に該当しない。
- **12/24　別の保有先**　8oWxM74 は [19:45:01の交換](https://solscan.io/tx/4h8AvX7XFvj2XbvaCYkjYNZPzBgbjz3UWJ58gtnLURg9oR4khbY9C3JFfeHLdMFgDXJV4iErDh534Bkpgw1UAjA4)でZReaLが200,000枚減り、SOLが6.600418112増えた。D31ooGQ は [19:25:39の交換](https://solscan.io/tx/5krAbcyBM84hQttGtjCwQn5KGL5WStvEHuWYx9JCcZLTpCBv1vRMkD8hb68QQz5NogjH2KxsvkU7gmD7nowWcQWt)でUSDTが76減り、ZReaLが38,697.878451枚増えた。

これらは個別の取引に関する記録。アドレスの名義、同一管理、ペアトークンとの関連は未確認。
