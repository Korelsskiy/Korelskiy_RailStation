IF DB_ID(N'KazanskyStationDB') IS NULL
BEGIN
    CREATE DATABASE KazanskyStationDB;
END
GO

USE KazanskyStationDB;
GO

IF OBJECT_ID(N'dbo.TrainCards', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.TrainCards
    (
        id INT IDENTITY(1,1) NOT NULL CONSTRAINT PK_TrainCards PRIMARY KEY,
        train_number NVARCHAR(20) NOT NULL,
        train_name NVARCHAR(100) NULL,
        direction NVARCHAR(20) NOT NULL,
        origin_station NVARCHAR(120) NOT NULL,
        destination_station NVARCHAR(120) NOT NULL,
        intermediate_stations NVARCHAR(MAX) NULL,
        scheduled_time DATETIME2(0) NOT NULL,
        actual_time DATETIME2(0) NULL,
        platform NVARCHAR(20) NULL,
        track_number NVARCHAR(20) NULL,
        status NVARCHAR(40) NOT NULL CONSTRAINT DF_TrainCards_status DEFAULT N'по расписанию',
        train_type NVARCHAR(80) NULL,
        carrier NVARCHAR(120) NULL,
        notes NVARCHAR(500) NULL,
        created_at DATETIME2(0) NOT NULL CONSTRAINT DF_TrainCards_created_at DEFAULT SYSDATETIME(),
        updated_at DATETIME2(0) NOT NULL CONSTRAINT DF_TrainCards_updated_at DEFAULT SYSDATETIME(),
        CONSTRAINT CK_TrainCards_direction CHECK (direction IN (N'arrival', N'departure')),
        CONSTRAINT CK_TrainCards_status CHECK (status IN (N'по расписанию', N'регистрация', N'посадка', N'прибыл', N'отправлен', N'задержан', N'отменен'))
    );
END
GO

IF NOT EXISTS (SELECT 1 FROM sys.indexes WHERE name = N'IX_TrainCards_Destination' AND object_id = OBJECT_ID(N'dbo.TrainCards'))
BEGIN
    CREATE INDEX IX_TrainCards_Destination ON dbo.TrainCards(destination_station);
END
GO

IF NOT EXISTS (SELECT 1 FROM sys.indexes WHERE name = N'IX_TrainCards_Origin' AND object_id = OBJECT_ID(N'dbo.TrainCards'))
BEGIN
    CREATE INDEX IX_TrainCards_Origin ON dbo.TrainCards(origin_station);
END
GO

IF NOT EXISTS (SELECT 1 FROM sys.indexes WHERE name = N'IX_TrainCards_ScheduledTime' AND object_id = OBJECT_ID(N'dbo.TrainCards'))
BEGIN
    CREATE INDEX IX_TrainCards_ScheduledTime ON dbo.TrainCards(scheduled_time);
END
GO
