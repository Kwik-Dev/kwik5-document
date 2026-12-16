---
title: "Lua"
chapter: true
weight: 100
translation: machine
translated_model: gemma4:26b-mlx
source_hash: 92de3f6b794c4d40
translated_at: "2026-12-16"
---

```lua
-- Enemy:

local Enemy = {}
Enemy.__index = Enemy

function Enemy.new()
	return setmetatable({}, Enemy)
end

-- Boss:

local Boss = setmetatable({}, Enemy)
Boss.__index = Boss

function Boss.new()
	return setmetatable({}, Boss)
end

-- Orc:

local Orc = {}

function Orc:method()

end

-- Orc methods and properties must be defined before you copy them!

local OrcBoss = setmetatable(copy(Orc), Boss)
OrcBoss.__index = OrcBoss

local OrcEnemy = setmetatable(copy(Orc), Enemy)
OrcEnemy.__index = OrcEnemy

-- You can construct the different orc types like this:

function Orc.enemy()
	return setmetatable({}, OrcEnemy)
end

function Orc.boss()
	return setmetatable({}, OrcBoss)
end

Orc.enemy()
Orc.boss()

-- or like this:

function OrcEnemy.new()
	return setmetatable({}, OrcEnemy)
end

function OrcBoss.new()
	return setmetatable({}, OrcBoss)
end

OrcEnemy.new()
OrcBoss.new()
```

```mermaid
classDiagram
    class Enemy {
        +new()
    }
    class Boss {
        +new()
    }
    class Orc {
        +method()
    }
    class OrcBoss {
        +new()
    }
    class OrcEnemy {
        +new()
    }
    Enemy <|-- Boss
    Boss <|-- OrcBoss
    Enemy <|-- OrcEnemy
    Orc --|> OrcBoss
    Orc --|> OrcEnemy
```

この図では：

白抜きの三角形が付いた矢印（<|--）は継承を表します。矢印の根元にあるクラスがスーパークラス、矢印の先端にあるクラスがサブクラスです。菱形が付いた矢印（--|>）はコンポジションを表します。これは、矢印の根元にあるクラスが、矢印の先端にあるクラスによって構成されていることを意味します。具体的には以下の通りです：

BossとOrcEnemyはEnemyのサブクラスです。OrcBossはBossのサブクラスです。OrcBossとOrcEnemyはOrcで構成されています。なお、これは簡略化された表現であり、Luaコードのすべての細かなニュアンスを反映しているわけではないことにご注意ください。例えば、copy(Orc)の操作は図には含まれていません。また、図内のnew()メソッドは、Luaコードにおけるsetmetatable({}, Class)の操作を表しています。Orcのmethod()は、定義される可能性のあるOrcのすべてのメソッドとプロパティを示すプレースホルダーです。

お役に立てれば幸いです。ご不明な点やさらに詳しい説明が必要な場合は、お気軽にお問い合わせください。

---
```js
// Base class Enemy
class Enemy {
    constructor() {
        // Enemy constructor code
    }
}

// Boss inherits from Enemy
class Boss extends Enemy {
    constructor() {
        super(); // Call the constructor of the parent class Enemy
        // Boss constructor code
    }
}

// Orc inherits from Enemy
class Orc extends Enemy {
    constructor() {
        super(); // Call the constructor of the parent class Enemy
        // Orc constructor code
    }

    method() {
        // Orc method code
    }
}

// OrcEnemy inherits from Enemy
class OrcEnemy extends Enemy {
    constructor() {
        super(); // Call the constructor of the parent class Enemy
        // OrcEnemy constructor code
    }
}

// OrcBoss inherits from Boss and Orc
// TypeScript does not support multiple inheritance, so we need to use composition for Orc
class OrcBoss extends Boss {
    private orc: Orc;

    constructor() {
        super(); // Call the constructor of the parent class Boss
        this.orc = new Orc(); // Composition: include an instance of Orc
        // OrcBoss constructor code
    }

    method() {
        return this.orc.method(); // Delegate the method call to the Orc instance
    }
}
```

TypeScriptでは多重継承が直接サポートされていません。しかし、コンポジション（合成）を利用することで同様の効果を得ることができます。例えば、OrcBossがOrcのインスタンスを保持し、そのメソッドへの呼び出しを委譲するように実装します。これにより、OrcBossはBossとOrcの両方のプロパティとメソッドを利用できるようになります。

OrcおよびOrcBossにおけるmethod()は、Luaコード内で実際に実装される内容のプレースホルダーです。コメント部分を、それらのメソッド内で実行すべき実際のコードに置き換えてください。ご不明な点やサポートが必要な場合は、お気軽にお問い合わせください。

----

```lua
-- Base class Enemy
Enemy = {}
Enemy.__index = Enemy

function Enemy.new()
    local self = setmetatable({}, Enemy)
    -- Enemy constructor code
    return self
end

-- Boss inherits from Enemy
Boss = setmetatable({}, Enemy)
Boss.__index = Boss

function Boss.new()
    local self = setmetatable(Enemy.new(), Boss)
    -- Boss constructor code
    return self
end

-- Orc inherits from Enemy
Orc = setmetatable({}, Enemy)
Orc.__index = Orc

function Orc.new()
    local self = setmetatable(Enemy.new(), Orc)
    -- Orc constructor code
    return self
end

function Orc:method()
    -- Orc method code
end

-- OrcEnemy inherits from Enemy
OrcEnemy = setmetatable({}, Enemy)
OrcEnemy.__index = OrcEnemy

function OrcEnemy.new()
    local self = setmetatable(Enemy.new(), OrcEnemy)
    -- OrcEnemy constructor code
    return self
end

-- OrcBoss inherits from Boss and has an instance of Orc
OrcBoss = setmetatable({}, Boss)
OrcBoss.__index = OrcBoss

function OrcBoss.new()
    local self = setmetatable(Boss.new(), OrcBoss)
    self.orc = Orc.new() -- Composition: include an instance of Orc
    -- OrcBoss constructor code
    return self
end

function OrcBoss:method()
    return self.orc:method() -- Delegate the method call to the Orc instance
end
```