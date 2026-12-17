execute if entity @s[tag=totheborder.elytra_converting] run return 0
tag @s add totheborder.elytra_converting
execute if items entity @s armor.chest minecraft:elytra run item replace entity @s armor.chest with minecraft:air
execute if items entity @s weapon.offhand minecraft:elytra run item replace entity @s weapon.offhand with minecraft:air
clear @s minecraft:elytra
give @s minecraft:netherite_ingot 2
tellraw @s [{"text":"[To the Edge of Reason] ","color":"gold","bold":true},{"text":"Elytra flight is disabled in this pack. Your elytra was converted into 2 Netherite Ingots. Use Create Aeronautics airships for travel.","color":"yellow"}]
advancement revoke @s only totheborder:elytra_replaced
schedule function totheborder:elytra_cooldown 2t
