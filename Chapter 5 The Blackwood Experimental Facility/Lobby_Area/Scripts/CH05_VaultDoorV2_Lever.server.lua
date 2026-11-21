-- CH05_VaultDoorV2 lever (Script). Put this Script directly inside the imported CH05_VaultDoorV2 model.
-- Press E on the lever: the lever swings forward, then the vault door slides sideways along its top rail.
-- Press E again to pull it back and close the door. Works however the model is rotated.
local TweenService = game:GetService("TweenService")
local model = script.Parent

local SLIDE_DISTANCE = model:GetAttribute("SlideDistance") or 17.5   -- studs (door clears the opening at ~16.4)
local LEVER_ANGLE   = math.rad(model:GetAttribute("LeverAngle") or 65)
local DOOR_TIME     = model:GetAttribute("DoorTime") or 4
local LEVER_TIME    = 0.45

local doorParts, armParts = {}, {}
local doorSteel, frameSteel, rail, pivotPart, leverBase
for _, p in ipairs(model:GetDescendants()) do
	if p:IsA("BasePart") then
		local n = p.Name
		p.Anchored = true
		if n:find("__Door_") then table.insert(doorParts, p) end
		if n:find("__LeverArm_") or n:find("__LeverPivot_") then table.insert(armParts, p) end
		if n:find("__Door_Steel") then doorSteel = p end
		if n:find("__Frame_Steel") then frameSteel = p end
		if n:find("__Rail_BlackIron") then rail = p end
		if n:find("__LeverPivot_") then pivotPart = p end
		if n:find("__LeverBase_BlackIron") then leverBase = p end
	end
end
assert(doorSteel and frameSteel and rail and pivotPart and leverBase, "VaultDoorV2: a named part is missing (did the import rename parts?)")

local function flat(v) v = Vector3.new(v.X, 0, v.Z) return v.Magnitude > 1e-3 and v.Unit or Vector3.zero end
local slideDir = flat(rail.Position - doorSteel.Position)          -- rail runs off to the open side
local frontDir = flat(doorSteel.Position - frameSteel.Position)    -- door sits in front of the frame
local leverAxis = Vector3.yAxis:Cross(frontDir)                   -- lever top swings toward the front
local pivot = pivotPart.Position

local doorClosed, armRest = {}, {}
for _, p in ipairs(doorParts) do doorClosed[p] = p.CFrame end
for _, p in ipairs(armParts) do armRest[p] = p.CFrame end

local prompt = Instance.new("ProximityPrompt")
prompt.ActionText = "Pull"
prompt.ObjectText = "Vault Lever"
prompt.KeyboardKeyCode = Enum.KeyCode.E
prompt.HoldDuration = 0
prompt.MaxActivationDistance = 10
prompt.RequiresLineOfSight = false
prompt.Parent = leverBase

local isOpen, busy = false, false

local function swingLever(toPulled)
	local alpha = Instance.new("NumberValue")
	alpha.Value = toPulled and 0 or 1
	local conn = alpha.Changed:Connect(function(a)
		local rot = CFrame.new(pivot) * CFrame.fromAxisAngle(leverAxis, LEVER_ANGLE * a) * CFrame.new(-pivot)
		for p, cf in pairs(armRest) do p.CFrame = rot * cf end
	end)
	local tw = TweenService:Create(alpha, TweenInfo.new(LEVER_TIME, Enum.EasingStyle.Back, Enum.EasingDirection.Out), {Value = toPulled and 1 or 0})
	tw:Play(); tw.Completed:Wait()
	conn:Disconnect(); alpha:Destroy()
end

local function moveDoor(open)
	local offset = open and slideDir * SLIDE_DISTANCE or Vector3.zero
	local info = TweenInfo.new(DOOR_TIME, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)
	local last
	for p, cf in pairs(doorClosed) do
		last = TweenService:Create(p, info, {CFrame = cf + offset})
		last:Play()
	end
	if last then last.Completed:Wait() end
end

prompt.Triggered:Connect(function()
	if busy then return end
	busy = true; prompt.Enabled = false
	swingLever(not isOpen)
	task.wait(0.3)
	moveDoor(not isOpen)
	isOpen = not isOpen
	prompt.ActionText = isOpen and "Push" or "Pull"
	busy = false; prompt.Enabled = true
end)
